from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count, Q
from django.utils import timezone

from .models import Job, Application
from .serializers import JobSerializer, ApplicationSerializer

class EmployerDashboardStatsView(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        if not hasattr(request.user, 'employer_profile'):
            return Response(
                {"detail": "Only employers can access this endpoint"}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        total_jobs = Job.objects.filter(company=request.user).count()
        active_jobs = Job.objects.filter(
            company=request.user,
            status='active',
            application_deadline__gte=timezone.now()
        ).count()
        
        total_applications = Application.objects.filter(
            job__company=request.user
        ).count()
        
        pending_applications = Application.objects.filter(
            job__company=request.user,
            status='pending'
        ).count()
        
        return Response({
            'totalJobs': total_jobs,
            'activeJobs': active_jobs,
            'totalApplications': total_applications,
            'pendingApplications': pending_applications,
        })

class EmployerJobListView(generics.ListAPIView):
    serializer_class = JobSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Job.objects.filter(company=self.request.user).order_by('-created_at')

class EmployerApplicationListView(generics.ListAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Application.objects.filter(
            job__company=self.request.user
        ).select_related('job', 'applicant').order_by('-applied_at')
