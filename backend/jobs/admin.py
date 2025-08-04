from django.contrib import admin
from .models import Job, JobCategory

@admin.register(JobCategory)
class JobCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'location', 'job_type', 'status', 'created_at')
    list_filter = ('job_type', 'experience_level', 'status', 'remote_allowed', 'category')
    search_fields = ('title', 'company__username', 'location', 'skills_required')
    readonly_fields = ('created_at', 'updated_at', 'applications_count')
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'company', 'category', 'description')
        }),
        ('Job Details', {
            'fields': ('job_type', 'experience_level', 'location', 'remote_allowed')
        }),
        ('Requirements', {
            'fields': ('requirements', 'responsibilities', 'skills_required')
        }),
        ('Compensation', {
            'fields': ('salary_min', 'salary_max', 'currency')
        }),
        ('Status & Dates', {
            'fields': ('status', 'application_deadline', 'created_at', 'updated_at')
        }),
        ('Statistics', {
            'fields': ('applications_count',)
        }),
    )
