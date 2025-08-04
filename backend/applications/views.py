from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Q
from django.shortcuts import get_object_or_404
from .models import Application, ApplicationStatusHistory
from .serializers import (
    ApplicationSerializer, ApplicationListSerializer, ApplicationDetailSerializer,
    ApplicationStatusUpdateSerializer, ApplicationStatusHistorySerializer
)
from jobs.models import Job

class ApplicationCreateView(generics.CreateAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        if self.request.user.user_type != 'job_seeker':
            raise permissions.PermissionDenied("Only job seekers can apply for jobs")
        
        job_id = self.request.data.get('job')
        job = get_object_or_404(Job, id=job_id)
        
        # Check if user already applied
        if Application.objects.filter(job=job, applicant=self.request.user).exists():
            raise serializers.ValidationError("You have already applied for this job")
        
        serializer.save()

class MyApplicationsView(generics.ListAPIView):
    serializer_class = ApplicationListSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Application.objects.filter(applicant=self.request.user)

class ApplicationDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ApplicationDetailSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.user_type == 'job_seeker':
            return Application.objects.filter(applicant=user)
        else:  # employer
            return Application.objects.filter(job__company=user)
    
    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return ApplicationStatusUpdateSerializer
        return ApplicationDetailSerializer
    
    def perform_update(self, serializer):
        application = self.get_object()
        if self.request.user.user_type == 'job_seeker':
            # Job seekers can only withdraw their applications
            if 'status' in serializer.validated_data and serializer.validated_data['status'] != 'withdrawn':
                raise permissions.PermissionDenied("Job seekers can only withdraw applications")
        serializer.save()

class JobApplicationsView(generics.ListAPIView):
    serializer_class = ApplicationListSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        job_id = self.kwargs['job_id']
        job = get_object_or_404(Job, id=job_id, company=self.request.user)
        return Application.objects.filter(job=job)

class ApplicationStatusHistoryView(generics.ListAPIView):
    serializer_class = ApplicationStatusHistorySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        application_id = self.kwargs['application_id']
        application = get_object_or_404(Application, id=application_id)
        
        # Check permissions
        user = self.request.user
        if user.user_type == 'job_seeker' and application.applicant != user:
            raise permissions.PermissionDenied()
        elif user.user_type == 'employer' and application.job.company != user:
            raise permissions.PermissionDenied()
        
        return ApplicationStatusHistory.objects.filter(application=application)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def application_stats(request):
    user = request.user
    
    if user.user_type == 'job_seeker':
        applications = Application.objects.filter(applicant=user)
        stats = {
            'total_applications': applications.count(),
            'pending': applications.filter(status='pending').count(),
            'reviewed': applications.filter(status='reviewed').count(),
            'shortlisted': applications.filter(status='shortlisted').count(),
            'interviewed': applications.filter(status='interviewed').count(),
            'accepted': applications.filter(status='accepted').count(),
            'rejected': applications.filter(status='rejected').count(),
        }
    else:  # employer
        applications = Application.objects.filter(job__company=user)
        stats = {
            'total_applications': applications.count(),
            'pending': applications.filter(status='pending').count(),
            'reviewed': applications.filter(status='reviewed').count(),
            'shortlisted': applications.filter(status='shortlisted').count(),
            'interviewed': applications.filter(status='interviewed').count(),
            'accepted': applications.filter(status='accepted').count(),
            'rejected': applications.filter(status='rejected').count(),
        }
    
    return Response(stats)
