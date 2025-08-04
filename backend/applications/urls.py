from django.urls import path
from . import views

urlpatterns = [
    path('apply/', views.ApplicationCreateView.as_view(), name='apply_job'),
    path('my-applications/', views.MyApplicationsView.as_view(), name='my_applications'),
    path('<int:pk>/', views.ApplicationDetailView.as_view(), name='application_detail'),
    path('job/<int:job_id>/', views.JobApplicationsView.as_view(), name='job_applications'),
    path('<int:application_id>/history/', views.ApplicationStatusHistoryView.as_view(), name='application_history'),
    path('stats/', views.application_stats, name='application_stats'),
]
