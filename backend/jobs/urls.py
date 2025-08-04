from django.urls import path
from . import views

urlpatterns = [
    path('', views.JobListCreateView.as_view(), name='job_list_create'),
    path('<int:pk>/', views.JobDetailView.as_view(), name='job_detail'),
    path('my-jobs/', views.MyJobsView.as_view(), name='my_jobs'),
    path('categories/', views.JobCategoryListView.as_view(), name='job_categories'),
    path('stats/', views.job_stats, name='job_stats'),
]
