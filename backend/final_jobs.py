import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal.settings')
django.setup()

from accounts.models import User, EmployerProfile
from jobs.models import Job, JobCategory

# Use existing admin user as employer
admin_user = User.objects.get(username='admin')
admin_user.user_type = 'employer'
admin_user.save()

# Create employer profile for admin
emp_profile, created = EmployerProfile.objects.get_or_create(
    user=admin_user,
    defaults={
        'company_name': 'TechCorp Solutions',
        'company_description': 'Leading technology company',
        'location': 'San Francisco, CA',
        'industry': 'Technology'
    }
)

# Create job categories
categories = {}
cat_names = ['Software Development', 'Data Science', 'Marketing', 'Design', 'Sales']
for name in cat_names:
    cat, created = JobCategory.objects.get_or_create(name=name)
    categories[name] = cat

# Sample jobs data
jobs_data = [
    ('Senior Python Developer', 'Software Development', 90000, 130000),
    ('React Frontend Developer', 'Software Development', 70000, 100000),
    ('Data Scientist', 'Data Science', 85000, 120000),
    ('UX/UI Designer', 'Design', 65000, 90000),
    ('DevOps Engineer', 'Software Development', 95000, 135000),
    ('Digital Marketing Manager', 'Marketing', 60000, 85000),
    ('Sales Representative', 'Sales', 45000, 70000),
    ('Full Stack Developer', 'Software Development', 80000, 110000),
    ('Machine Learning Engineer', 'Data Science', 110000, 150000),
    ('Product Manager', 'Software Development', 100000, 140000),
    ('Graphic Designer', 'Design', 45000, 65000),
    ('Backend Developer', 'Software Development', 75000, 105000),
    ('iOS Developer', 'Software Development', 80000, 115000),
    ('Data Analyst', 'Data Science', 60000, 85000),
    ('Social Media Manager', 'Marketing', 45000, 65000),
    ('QA Engineer', 'Software Development', 50000, 75000),
    ('Business Analyst', 'Software Development', 65000, 85000),
    ('Content Marketing Specialist', 'Marketing', 50000, 70000),
    ('Web Designer', 'Design', 45000, 70000),
    ('Account Executive', 'Sales', 60000, 90000),
    ('Java Developer', 'Software Development', 75000, 105000),
    ('Brand Manager', 'Marketing', 65000, 90000),
    ('Database Administrator', 'Software Development', 80000, 110000),
    ('Technical Writer', 'Software Development', 50000, 70000),
    ('Sales Manager', 'Sales', 70000, 100000)
]

# Create jobs
created_count = 0
for title, cat_name, min_sal, max_sal in jobs_data:
    try:
        job, created = Job.objects.get_or_create(
            title=title,
            defaults={
                'company': admin_user,
                'category': categories[cat_name],
                'description': f'Exciting {title} position at TechCorp Solutions. Join our dynamic team!',
                'requirements': f'Bachelor\'s degree, relevant experience in {cat_name.lower()}, strong communication skills.',
                'location': 'San Francisco, CA',
                'job_type': 'full_time',
                'experience_level': 'mid',
                'salary_min': min_sal,
                'salary_max': max_sal,
                'status': 'active'
            }
        )
        if created:
            created_count += 1
    except Exception as e:
        print(f'Error creating {title}: {e}')

print(f'✅ Successfully created {created_count} sample jobs!')
print(f'📊 Total jobs in database: {Job.objects.count()}')
print(f'🏢 Company: TechCorp Solutions')
print(f'👤 Employer: {admin_user.username}')
