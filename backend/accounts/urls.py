from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('profile/', views.profile, name='profile'),
    path('job-seeker-profile/', views.JobSeekerProfileView.as_view(), name='job_seeker_profile'),
    path('employer-profile/', views.EmployerProfileView.as_view(), name='employer_profile'),
]
