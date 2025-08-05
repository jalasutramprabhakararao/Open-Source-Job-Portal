from rest_framework import status, generics, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .models import User, JobSeekerProfile, EmployerProfile
from .serializers import (
    UserRegistrationSerializer, UserLoginSerializer, UserSerializer,
    JobSeekerProfileSerializer, EmployerProfileSerializer
)

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    print(f"Registration request data: {request.data}")  # Debug logging
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)
    print(f"Registration validation errors: {serializer.errors}")  # Debug logging
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    serializer = UserLoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):
    user = request.user
    user_data = UserSerializer(user).data
    
    if user.user_type == 'job_seeker':
        try:
            profile = user.job_seeker_profile
            profile_data = JobSeekerProfileSerializer(profile).data
        except JobSeekerProfile.DoesNotExist:
            profile_data = None
    else:
        try:
            profile = user.employer_profile
            profile_data = EmployerProfileSerializer(profile).data
        except EmployerProfile.DoesNotExist:
            profile_data = None
    
    return Response({
        'user': user_data,
        'profile': profile_data
    })

class JobSeekerProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = JobSeekerProfileSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        profile, created = JobSeekerProfile.objects.get_or_create(user=self.request.user)
        return profile

class EmployerProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = EmployerProfileSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        try:
            return self.request.user.employer_profile
        except EmployerProfile.DoesNotExist:
            raise serializers.ValidationError({
                'error': 'profile_not_found',
                'message': 'Employer profile does not exist',
                'action_required': 'create_profile'
            })
    
    def get(self, request, *args, **kwargs):
        try:
            return super().get(request, *args, **kwargs)
        except serializers.ValidationError as e:
            return Response(e.detail, status=status.HTTP_404_NOT_FOUND)
    
    def post(self, request, *args, **kwargs):
        # Handle profile creation
        if hasattr(request.user, 'employer_profile'):
            return Response(
                {'error': 'Profile already exists'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
            
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    def patch(self, request, *args, **kwargs):
        try:
            return super().patch(request, *args, **kwargs)
        except serializers.ValidationError as e:
            return Response(e.detail, status=status.HTTP_404_NOT_FOUND)
    
    def perform_update(self, serializer):
        # Add any additional validation before saving
        instance = serializer.save()
        return instance
