from rest_framework import serializers
from .models import Job, JobCategory
from accounts.serializers import UserSerializer

class JobCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = JobCategory
        fields = '__all__'

class JobSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source='company.employer_profile.company_name', read_only=True)
    company_logo = serializers.ImageField(source='company.employer_profile.logo', read_only=True)
    applications_count = serializers.ReadOnlyField()
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Job
        fields = '__all__'
        read_only_fields = ('company', 'created_at', 'updated_at', 'applications_count')
    
    def create(self, validated_data):
        validated_data['company'] = self.context['request'].user
        return super().create(validated_data)

class JobListSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source='company.employer_profile.company_name', read_only=True)
    company_logo = serializers.ImageField(source='company.employer_profile.logo', read_only=True)
    applications_count = serializers.ReadOnlyField()
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Job
        fields = ('id', 'title', 'company_name', 'company_logo', 'location', 'job_type', 
                 'experience_level', 'salary_min', 'salary_max', 'currency', 'remote_allowed',
                 'created_at', 'applications_count', 'category_name', 'status')

class JobDetailSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source='company.employer_profile.company_name', read_only=True)
    company_logo = serializers.ImageField(source='company.employer_profile.logo', read_only=True)
    company_description = serializers.CharField(source='company.employer_profile.company_description', read_only=True)
    applications_count = serializers.ReadOnlyField()
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Job
        fields = '__all__'
