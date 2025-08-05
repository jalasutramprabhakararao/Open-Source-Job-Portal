import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal.settings')
django.setup()

from accounts.models import User, EmployerProfile
from jobs.models import Job, JobCategory
from datetime import datetime

# Create employer and categories first
try:
    # Create employer
    employer = User.objects.create_user(
        username='democorp',
        email='hr@democorp.com',
        password='demo123',
        user_type='employer',
        first_name='Demo',
        last_name='Corporation'
    )
    
    # Create employer profile
    EmployerProfile.objects.create(
        user=employer,
        company_name='Demo Corporation',
        company_description='Leading technology company',
        location='San Francisco, CA',
        industry='Technology'
    )
    
    # Create categories
    categories = {}
    cat_names = ['Software Development', 'Marketing', 'Design', 'Sales', 'Data Science']
    for name in cat_names:
        categories[name] = JobCategory.objects.create(name=name)
    
    # Bulk create jobs
    jobs_to_create = []
    job_data = [
        ('Senior Python Developer', 'Software Development', 90000, 130000),
        ('React Frontend Developer', 'Software Development', 70000, 100000),
        ('Data Scientist', 'Data Science', 85000, 120000),
        ('Marketing Manager', 'Marketing', 60000, 85000),
        ('UX/UI Designer', 'Design', 65000, 90000),
        ('DevOps Engineer', 'Software Development', 95000, 135000),
        ('Sales Representative', 'Sales', 45000, 70000),
        ('Full Stack Developer', 'Software Development', 80000, 110000),
        ('Product Manager', 'Software Development', 100000, 140000),
        ('Graphic Designer', 'Design', 45000, 65000),
        ('Digital Marketing Specialist', 'Marketing', 50000, 70000),
        ('Backend Developer', 'Software Development', 75000, 105000),
        ('Machine Learning Engineer', 'Data Science', 110000, 150000),
        ('Sales Manager', 'Sales', 70000, 100000),
        ('Content Marketing Manager', 'Marketing', 55000, 75000),
        ('iOS Developer', 'Software Development', 80000, 115000),
        ('Data Analyst', 'Data Science', 60000, 85000),
        ('UI Designer', 'Design', 50000, 70000),
        ('Account Executive', 'Sales', 60000, 90000),
        ('Social Media Manager', 'Marketing', 45000, 65000),
        ('Java Developer', 'Software Development', 75000, 105000),
        ('Business Intelligence Analyst', 'Data Science', 70000, 95000),
        ('Brand Manager', 'Marketing', 65000, 90000),
        ('Frontend Developer', 'Software Development', 65000, 90000),
        ('Web Designer', 'Design', 45000, 65000)
    ]
    
    for title, category_name, min_sal, max_sal in job_data:
        jobs_to_create.append(Job(
            title=title,
            company=employer,
            category=categories[category_name],
            description=f'Exciting opportunity for a {title} to join our dynamic team. We offer competitive compensation and excellent benefits.',
            requirements=f'Bachelor\'s degree, relevant experience in {category_name.lower()}, strong communication skills, team player.',
            location='San Francisco, CA',
            job_type='full_time',
            experience_level='mid',
            salary_min=min_sal,
            salary_max=max_sal,
            status='active'
        ))
    
    # Bulk create all jobs at once
    Job.objects.bulk_create(jobs_to_create)
    
    print(f'✅ Successfully created {len(jobs_to_create)} sample jobs!')
    print(f'📊 Total jobs in database: {Job.objects.count()}')
    print(f'🏢 Employer: {employer.username}')
    print(f'📂 Categories: {", ".join(cat_names)}')
    
except Exception as e:
    print(f'❌ Error: {e}')
    # If employer already exists, just create jobs
    try:
        employer = User.objects.get(username='democorp')
        print('Using existing employer...')
        
        # Create jobs with existing employer
        jobs_created = 0
        for title, category_name, min_sal, max_sal in job_data[:10]:  # Create 10 jobs
            category, _ = JobCategory.objects.get_or_create(name=category_name)
            job, created = Job.objects.get_or_create(
                title=title,
                company=employer,
                defaults={
                    'category': category,
                    'description': f'Great opportunity for {title}.',
                    'requirements': 'Relevant experience required.',
                    'location': 'San Francisco, CA',
                    'salary_min': min_sal,
                    'salary_max': max_sal,
                    'job_type': 'full_time',
                    'experience_level': 'mid'
                }
            )
            if created:
                jobs_created += 1
        
        print(f'✅ Created {jobs_created} additional jobs!')
        print(f'📊 Total jobs: {Job.objects.count()}')
    except Exception as e2:
        print(f'❌ Final error: {e2}')
