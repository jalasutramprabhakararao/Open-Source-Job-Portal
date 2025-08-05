import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal.settings')
django.setup()

from django.contrib.auth import get_user_model
from jobs.models import Job, JobCategory
from accounts.models import EmployerProfile

def create_sample_data():
    print("Creating sample data...")
    
    # Get or create admin user
    User = get_user_model()
    admin = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@example.com',
            'first_name': 'Admin',
            'last_name': 'User',
            'is_staff': True,
            'is_superuser': True,
            'user_type': 'employer'
        }
    )[0]
    admin.set_password('admin123')
    admin.save()
    
    # Create employer profile
    EmployerProfile.objects.get_or_create(
        user=admin,
        defaults={
            'company_name': 'Admin Company',
            'company_description': 'Default admin company',
            'company_website': 'https://example.com',
            'company_size': '11-50',
            'industry': 'Technology',
            'location': 'New York, NY'
        }
    )
    
    # Create categories
    categories = [
        ('Software Development', 'Software development jobs'),
        ('Design', 'Design and creative jobs'),
        ('Marketing', 'Marketing and sales jobs')
    ]
    
    for name, desc in categories:
        JobCategory.objects.get_or_create(name=name, defaults={'description': desc})
    
    # Create sample job
    Job.objects.get_or_create(
        title='Senior Python Developer',
        company=admin,
        defaults={
            'description': 'Looking for an experienced Python developer.',
            'requirements': '5+ years Python, Django, REST APIs',
            'responsibilities': 'Develop web applications',
            'category': JobCategory.objects.get(name='Software Development'),
            'job_type': 'full_time',
            'experience_level': 'senior',
            'location': 'Remote',
            'remote_allowed': True,
            'salary_min': 100000,
            'salary_max': 150000,
            'currency': 'USD',
            'skills_required': 'Python, Django, REST',
            'status': 'active'
        }
    )
    
    print("Sample data created successfully!")

if __name__ == "__main__":
    create_sample_data()
