from django.contrib import admin
from .models import Application, ApplicationStatusHistory

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('applicant_name', 'job', 'company_name', 'status', 'applied_at')
    list_filter = ('status', 'applied_at', 'job__job_type', 'job__experience_level')
    search_fields = ('applicant__username', 'applicant__email', 'job__title', 'job__company__username')
    readonly_fields = ('applied_at', 'updated_at')
    date_hierarchy = 'applied_at'
    
    fieldsets = (
        ('Application Info', {
            'fields': ('job', 'applicant', 'status')
        }),
        ('Application Details', {
            'fields': ('cover_letter', 'resume', 'employer_notes')
        }),
        ('Timestamps', {
            'fields': ('applied_at', 'updated_at')
        }),
    )

@admin.register(ApplicationStatusHistory)
class ApplicationStatusHistoryAdmin(admin.ModelAdmin):
    list_display = ('application', 'old_status', 'new_status', 'changed_by', 'changed_at')
    list_filter = ('old_status', 'new_status', 'changed_at')
    search_fields = ('application__applicant__username', 'application__job__title')
    readonly_fields = ('changed_at',)
    date_hierarchy = 'changed_at'
