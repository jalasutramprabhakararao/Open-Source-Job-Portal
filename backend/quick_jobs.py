#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal.settings')
django.setup()

from django.contrib.auth import get_user_model
from accounts.models import EmployerProfile
from jobs.models import Job, JobCategory

User = get_user_model()

# Create job categories
categories = ['Software Development', 'Data Science', 'Marketing', 'Sales', 'Design', 'Finance', 'Human Resources', 'Customer Support']
for cat_name in categories:
    JobCategory.objects.get_or_create(name=cat_name)

# Create employer user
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
EmployerProfile.objects.get_or_create(
    user=employer,
    defaults={
        'company_name': 'TechCorp Solutions',
        'company_description': 'Leading technology company',
        'location': 'San Francisco, CA'
    }
)

# Quick job creation
jobs = [
    ('Senior Python Developer', 'Software Development', 90000, 130000),
    ('React Frontend Developer', 'Software Development', 70000, 100000),
    ('Data Scientist', 'Data Science', 85000, 120000),
    ('Digital Marketing Manager', 'Marketing', 60000, 85000),
    ('UX/UI Designer', 'Design', 65000, 90000),
    ('DevOps Engineer', 'Software Development', 95000, 135000),
    ('Sales Representative', 'Sales', 45000, 70000),
    ('Financial Analyst', 'Finance', 55000, 75000),
    ('HR Generalist', 'Human Resources', 50000, 70000),
    ('Customer Success Manager', 'Customer Support', 60000, 80000),
    ('Machine Learning Engineer', 'Data Science', 120000, 160000),
    ('iOS Developer', 'Software Development', 80000, 110000),
    ('Graphic Designer', 'Design', 40000, 55000),
    ('Business Analyst', 'Software Development', 65000, 85000),
    ('QA Engineer', 'Software Development', 50000, 70000),
    ('Social Media Manager', 'Marketing', 40000, 55000),
    ('Database Administrator', 'Software Development', 80000, 110000),
    ('Account Executive', 'Sales', 70000, 95000),
    ('Technical Writer', 'Software Development', 50000, 70000),
    ('Full Stack Developer', 'Software Development', 85000, 115000),
    ('Marketing Coordinator', 'Marketing', 35000, 45000),
    ('Product Manager', 'Software Development', 110000, 150000),
    ('Content Writer', 'Marketing', 40000, 55000),
    ('Java Developer', 'Software Development', 75000, 105000),
    ('Sales Manager', 'Sales', 80000, 120000),
]

created_count = 0
for title, cat_name, sal_min, sal_max in jobs:
    category = JobCategory.objects.get(name=cat_name)
    
    job, created = Job.objects.get_or_create(
        title=title,
        defaults={
            'company': employer,  # Use User instance directly
            'description': f'We are looking for a talented {title} to join our growing team. This role offers excellent growth opportunities.',
            'requirements': f'Bachelor\'s degree, relevant experience, strong problem-solving skills.',
            'job_type': 'full_time',
            'experience_level': 'mid',
            'salary_min': sal_min,
            'salary_max': sal_max,
            'location': 'San Francisco, CA',
            'category': category,
            'status': 'active'
        }
    )
    if created:
        created_count += 1

print(f'✅ Created {created_count} sample jobs!')
print(f'📊 Total jobs: {Job.objects.count()}')
