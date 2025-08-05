from django.urls import path
from . import views
from .views_employer import EmployerDashboardStatsView, EmployerJobListView, EmployerApplicationListView

urlpatterns = [
    # Public job endpoints
    path('', views.JobListCreateView.as_view(), name='job_list_create'),
    path('<int:pk>/', views.JobDetailView.as_view(), name='job_detail'),
    path('categories/', views.JobCategoryListView.as_view(), name='job_categories'),
    path('stats/', views.job_stats, name='job_stats'),
    
    # Employer-specific endpoints
    path('employer/dashboard-stats/', EmployerDashboardStatsView.as_view(), name='employer_dashboard_stats'),
    path('employer/jobs/', EmployerJobListView.as_view(), name='employer_job_list'),
    path('employer/applications/', EmployerApplicationListView.as_view(), name='employer_application_list'),
    path('my-jobs/', views.MyJobsView.as_view(), name='my_jobs'),  # Keeping for backward compatibility
]
