from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from .models import User, JobSeekerProfile, EmployerProfile

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)
    
    # Employer profile fields (optional, only required if user_type is 'employer')
    company_name = serializers.CharField(write_only=True, required=False, allow_blank=True)
    company_description = serializers.CharField(write_only=True, required=False, allow_blank=True)
    company_website = serializers.URLField(write_only=True, required=False, allow_blank=True)
    company_size = serializers.CharField(write_only=True, required=False, allow_blank=True)
    industry = serializers.CharField(write_only=True, required=False, allow_blank=True)
    location = serializers.CharField(write_only=True, required=False, allow_blank=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password_confirm', 'first_name', 
                 'last_name', 'user_type', 'phone', 'company_name', 'company_description',
                 'company_website', 'company_size', 'industry', 'location')

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({"password_confirm": "Passwords don't match"})
            
        # Validate employer profile data if user is an employer
        if attrs.get('user_type') == 'employer':
            if not attrs.get('company_name'):
                raise serializers.ValidationError({"company_name": "Company name is required for employer accounts"})
            if not attrs.get('company_description'):
                raise serializers.ValidationError({"company_description": "Company description is required for employer accounts"})
                
        return attrs

    def create(self, validated_data):
        # Extract employer profile data
        profile_data = {}
        profile_fields = ['company_name', 'company_description', 'company_website', 
                         'company_size', 'industry', 'location']
        
        for field in profile_fields:
            if field in validated_data:
                profile_data[field] = validated_data.pop(field)
                
        validated_data.pop('password_confirm')
        user = User.objects.create_user(**validated_data)
        
        # Create profile based on user type
        if user.user_type == 'job_seeker':
            JobSeekerProfile.objects.create(user=user)
        else:
            # Create employer profile with provided data
            EmployerProfile.objects.create(user=user, **profile_data)
        
        return user

class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')

        if username and password:
            user = authenticate(username=username, password=password)
            if not user:
                raise serializers.ValidationError('Invalid credentials')
            if not user.is_active:
                raise serializers.ValidationError('User account is disabled')
            attrs['user'] = user
            return attrs
        else:
            raise serializers.ValidationError('Must include username and password')

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 
                 'user_type', 'phone', 'created_at')
        read_only_fields = ('id', 'created_at')

class JobSeekerProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = JobSeekerProfile
        exclude = []  # Temporarily exclude disabled fields

class EmployerProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = EmployerProfile
        exclude = []  # Temporarily exclude disabled fields
