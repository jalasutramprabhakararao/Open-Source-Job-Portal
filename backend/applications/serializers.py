from rest_framework import serializers
from .models import Application, ApplicationStatusHistory
from jobs.serializers import JobListSerializer
from accounts.serializers import UserSerializer

class ApplicationSerializer(serializers.ModelSerializer):
    applicant_name = serializers.ReadOnlyField()
    job_title = serializers.CharField(source='job.title', read_only=True)
    company_name = serializers.ReadOnlyField()
    
    class Meta:
        model = Application
        fields = '__all__'
        read_only_fields = ('applicant', 'applied_at', 'updated_at')
    
    def create(self, validated_data):
        validated_data['applicant'] = self.context['request'].user
        return super().create(validated_data)

class ApplicationListSerializer(serializers.ModelSerializer):
    applicant_name = serializers.ReadOnlyField()
    job_title = serializers.CharField(source='job.title', read_only=True)
    company_name = serializers.ReadOnlyField()
    job_location = serializers.CharField(source='job.location', read_only=True)
    job_type = serializers.CharField(source='job.job_type', read_only=True)
    
    class Meta:
        model = Application
        fields = ('id', 'job', 'job_title', 'company_name', 'job_location', 'job_type',
                 'applicant_name', 'status', 'applied_at', 'updated_at')

class ApplicationDetailSerializer(serializers.ModelSerializer):
    job = JobListSerializer(read_only=True)
    applicant = UserSerializer(read_only=True)
    applicant_name = serializers.ReadOnlyField()
    company_name = serializers.ReadOnlyField()
    
    class Meta:
        model = Application
        fields = '__all__'

class ApplicationStatusUpdateSerializer(serializers.ModelSerializer):
    notes = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = Application
        fields = ('status', 'employer_notes', 'notes')
    
    def update(self, instance, validated_data):
        notes = validated_data.pop('notes', '')
        old_status = instance.status
        new_status = validated_data.get('status', old_status)
        
        # Create status history if status changed
        if old_status != new_status:
            ApplicationStatusHistory.objects.create(
                application=instance,
                old_status=old_status,
                new_status=new_status,
                changed_by=self.context['request'].user,
                notes=notes
            )
        
        return super().update(instance, validated_data)

class ApplicationStatusHistorySerializer(serializers.ModelSerializer):
    changed_by_name = serializers.CharField(source='changed_by.username', read_only=True)
    
    class Meta:
        model = ApplicationStatusHistory
        fields = '__all__'
