#!/usr/bin/env python
import os
import sys
import django

# Add the project directory to the Python path
sys.path.append('/path/to/your/project')

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal.settings')
django.setup()

from django.contrib.auth import get_user_model
from accounts.models import EmployerProfile
from jobs.models import Job, JobCategory

User = get_user_model()

# Create job categories first
categories = [
    'Software Development', 'Data Science', 'Marketing', 'Sales', 
    'Design', 'Finance', 'Human Resources', 'Customer Support'
]

for cat_name in categories:
    JobCategory.objects.get_or_create(name=cat_name)

# Create a sample employer
employer, created = User.objects.get_or_create(
    username='techcorp',
    defaults={
        'email': 'hr@techcorp.com',
        'first_name': 'Tech',
        'last_name': 'Corp',
        'user_type': 'employer'
    }
)

if created:
    employer.set_password('password123')
    employer.save()

# Create employer profile
emp_profile, created = EmployerProfile.objects.get_or_create(
    user=employer,
    defaults={
        'company_name': 'TechCorp Solutions',
        'company_description': 'Leading technology company',
        'location': 'San Francisco, CA'
    }
)

# Sample jobs data
jobs_data = [
    ('Senior Python Developer', 'Software Development', 'full_time', 'senior', 90000, 130000),
    ('React Frontend Developer', 'Software Development', 'full_time', 'mid', 70000, 100000),
    ('Data Scientist', 'Data Science', 'full_time', 'mid', 85000, 120000),
    ('Digital Marketing Manager', 'Marketing', 'full_time', 'mid', 60000, 85000),
    ('UX/UI Designer', 'Design', 'full_time', 'mid', 65000, 90000),
    ('DevOps Engineer', 'Software Development', 'full_time', 'senior', 95000, 135000),
    ('Sales Representative', 'Sales', 'full_time', 'junior', 45000, 70000),
    ('Financial Analyst', 'Finance', 'full_time', 'junior', 55000, 75000),
    ('HR Generalist', 'Human Resources', 'full_time', 'mid', 50000, 70000),
    ('Customer Success Manager', 'Customer Support', 'full_time', 'mid', 60000, 80000),
    ('Machine Learning Engineer', 'Data Science', 'full_time', 'senior', 120000, 160000),
    ('iOS Developer', 'Software Development', 'full_time', 'mid', 80000, 110000),
    ('Graphic Designer', 'Design', 'full_time', 'junior', 40000, 55000),
    ('Business Analyst', 'Software Development', 'full_time', 'mid', 65000, 85000),
    ('QA Engineer', 'Software Development', 'full_time', 'junior', 50000, 70000),
    ('Social Media Manager', 'Marketing', 'full_time', 'junior', 40000, 55000),
    ('Database Administrator', 'Software Development', 'full_time', 'senior', 80000, 110000),
    ('Account Executive', 'Sales', 'full_time', 'mid', 70000, 95000),
    ('Technical Writer', 'Software Development', 'full_time', 'junior', 50000, 70000),
    ('Full Stack Developer', 'Software Development', 'full_time', 'mid', 85000, 115000),
    ('Marketing Coordinator', 'Marketing', 'full_time', 'entry', 35000, 45000),
    ('Product Manager', 'Software Development', 'full_time', 'senior', 110000, 150000),
    ('Content Writer', 'Marketing', 'full_time', 'junior', 40000, 55000),
    ('Java Developer', 'Software Development', 'full_time', 'mid', 75000, 105000),
    ('Sales Manager', 'Sales', 'full_time', 'senior', 80000, 120000),
]

# Create jobs
created_count = 0
for title, cat_name, job_type, exp_level, sal_min, sal_max in jobs_data:
    category = JobCategory.objects.get(name=cat_name)
    
    job, created = Job.objects.get_or_create(
        title=title,
        defaults={
            'company': emp_profile,
            'description': f'We are looking for a talented {title} to join our team. This is an excellent opportunity to work with cutting-edge technologies.',
            'requirements': f'Bachelor\'s degree, relevant experience in {cat_name.lower()}, strong communication skills.',
            'job_type': job_type,
            'experience_level': exp_level,
            'salary_min': sal_min,
            'salary_max': sal_max,
            'location': 'San Francisco, CA',
            'category': category,
            'status': 'active'
        }
    )
    if created:
        created_count += 1

print(f'Created {created_count} sample jobs successfully!')
print(f'Total jobs in database: {Job.objects.count()}')
