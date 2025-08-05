from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from jobs.models import Job, JobCategory
from accounts.models import EmployerProfile

class Command(BaseCommand):
    help = 'Create sample job data for testing'

    def handle(self, *args, **options):
        self.stdout.write("Starting to create sample data...")
        
        # Get or create admin user
        User = get_user_model()
        try:
            admin = User.objects.get(username='admin')
            self.stdout.write("Found admin user")
        except User.DoesNotExist:
            self.stdout.write("Creating admin user...")
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@example.com',
                password='admin123',
                first_name='Admin',
                last_name='User',
                user_type='employer'
            )
            self.stdout.write("Created admin user")
        
        # Create employer profile for admin if it doesn't exist
        try:
            employer_profile = EmployerProfile.objects.get(user=admin)
            self.stdout.write("Found employer profile for admin")
        except EmployerProfile.DoesNotExist:
            self.stdout.write("Creating employer profile for admin...")
            employer_profile = EmployerProfile.objects.create(
                user=admin,
                company_name='Admin Company',
                company_description='Default admin company',
                company_website='https://example.com',
                company_size='11-50',
                industry='Technology',
                location='New York, NY'
            )
            self.stdout.write("Created employer profile for admin")
        
        # Create job categories
        categories = [
            ('Software Development', 'Jobs related to software development and programming'),
            ('Design & Creative', 'Jobs in design, creative arts, and multimedia'),
            ('Marketing & Sales', 'Jobs in marketing, sales, and business development'),
            ('Data Science', 'Jobs in data analysis, machine learning, and AI'),
            ('Business & Management', 'Management and business operations roles')
        ]
        
        category_objs = {}
        for name, description in categories:
            category, created = JobCategory.objects.get_or_create(
                name=name,
                defaults={'description': description}
            )
            if created:
                self.stdout.write(f"Created category: {name}")
            category_objs[name] = category
        
        # Create sample jobs
        sample_jobs = [
            {
                'title': 'Senior Python Developer',
                'description': 'We are looking for an experienced Python developer to join our team.',
                'requirements': '5+ years of Python experience, Django/Flask, REST APIs, PostgreSQL, Docker, AWS',
                'responsibilities': 'Develop and maintain web applications, write clean and efficient code',
                'category': category_objs['Software Development'],
                'job_type': 'full_time',
                'experience_level': 'senior',
                'location': 'New York, NY',
                'remote_allowed': True,
                'salary_min': 120000,
                'salary_max': 160000,
                'currency': 'USD',
                'skills_required': 'Python, Django, REST APIs, PostgreSQL, Docker, AWS',
                'status': 'active'
            },
            {
                'title': 'Frontend Developer (React)',
                'description': 'Join our team as a Frontend Developer and help us build amazing user experiences with React.',
                'requirements': '3+ years of React experience, JavaScript/TypeScript, HTML/CSS, Redux, REST APIs',
                'responsibilities': 'Develop and maintain user interfaces, implement responsive designs',
                'category': category_objs['Software Development'],
                'job_type': 'full_time',
                'experience_level': 'mid',
                'location': 'San Francisco, CA',
                'remote_allowed': True,
                'salary_min': 100000,
                'salary_max': 150000,
                'currency': 'USD',
                'skills_required': 'React, JavaScript, TypeScript, HTML, CSS, Redux',
                'status': 'active'
            },
            {
                'title': 'UX/UI Designer',
                'description': "We're looking for a talented UX/UI Designer to create amazing user experiences.",
                'requirements': 'Portfolio required, 3+ years of design experience, Figma/Sketch, user research',
                'responsibilities': 'Design user interfaces, create prototypes, conduct user research',
                'category': category_objs['Design & Creative'],
                'job_type': 'full_time',
                'experience_level': 'mid',
                'location': 'Austin, TX',
                'remote_allowed': True,
                'salary_min': 85000,
                'salary_max': 130000,
                'currency': 'USD',
                'skills_required': 'UI/UX Design, Figma, Sketch, User Research, Prototyping',
                'status': 'active'
            }
        ]
        
        for job_data in sample_jobs:
            job, created = Job.objects.get_or_create(
                title=job_data['title'],
                company=admin,
                defaults=job_data
            )
            if created:
                self.stdout.write(f"Created job: {job.title}")
            else:
                self.stdout.write(f"Job already exists: {job.title}")
        
        self.stdout.write(self.style.SUCCESS('Successfully created sample data!'))
