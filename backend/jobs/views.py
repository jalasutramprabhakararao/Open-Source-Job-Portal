from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db.models import Q
from .models import Job, JobCategory
from .serializers import JobSerializer, JobListSerializer, JobDetailSerializer, JobCategorySerializer
from .filters import JobFilter

class JobListCreateView(generics.ListCreateAPIView):
    queryset = Job.objects.filter(status='active')
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = JobFilter
    search_fields = ['title', 'description', 'skills_required', 'location']
    ordering_fields = ['created_at', 'salary_min', 'salary_max']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return JobListSerializer
        return JobSerializer
    
    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]
    
    def perform_create(self, serializer):
        if self.request.user.user_type != 'employer':
            raise permissions.PermissionDenied("Only employers can create job postings")
        serializer.save()

class JobDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Job.objects.all()
    serializer_class = JobDetailSerializer
    
    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]
    
    def get_object(self):
        obj = super().get_object()
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            if obj.company != self.request.user:
                raise permissions.PermissionDenied("You can only modify your own job postings")
        return obj

class MyJobsView(generics.ListAPIView):
    serializer_class = JobListSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Job.objects.filter(company=self.request.user)

class JobCategoryListView(generics.ListCreateAPIView):
    queryset = JobCategory.objects.all()
    serializer_class = JobCategorySerializer
    
    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def job_stats(request):
    total_jobs = Job.objects.filter(status='active').count()
    total_companies = Job.objects.filter(status='active').values('company').distinct().count()
    job_types = Job.objects.filter(status='active').values('job_type').distinct()
    
    return Response({
        'total_jobs': total_jobs,
        'total_companies': total_companies,
        'job_types': [{'value': jt['job_type'], 'label': dict(Job.JOB_TYPE_CHOICES)[jt['job_type']]} for jt in job_types]
    })
