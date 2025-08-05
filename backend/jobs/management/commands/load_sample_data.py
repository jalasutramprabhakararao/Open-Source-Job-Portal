from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from jobs.models import Job, JobCategory
from accounts.models import EmployerProfile

class Command(BaseCommand):
    help = 'Load sample job categories and jobs for testing'

    def handle(self, *args, **options):
        User = get_user_model()
        
        # Get or create admin user
        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'is_staff': True,
                'is_superuser': True,
                'user_type': 'employer'
            }
        )
        
        if created:
            admin.set_password('admin123')
            admin.save()
            self.stdout.write(self.style.SUCCESS('Created admin user'))
        
        # Create employer profile for admin if it doesn't exist
        employer_profile, created = EmployerProfile.objects.get_or_create(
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
        
        if created:
            self.stdout.write(self.style.SUCCESS('Created employer profile for admin'))
        
        # Create job categories
        categories = [
            ('Software Development', 'Jobs related to software development and programming'),
            ('Design & Creative', 'Jobs in design, creative arts, and multimedia'),
            ('Marketing & Sales', 'Jobs in marketing, sales, and business development'),
            ('Data Science', 'Jobs in data analysis, machine learning, and AI'),
            ('Business & Management', 'Management and business operations roles')
        ]
        
        created_categories = []
        for name, description in categories:
            category, created = JobCategory.objects.get_or_create(
                name=name,
                defaults={'description': description}
            )
            if created:
                created_categories.append(name)
        
        if created_categories:
            self.stdout.write(self.style.SUCCESS(f'Created categories: {", ".join(created_categories)}'))
        
        # Create sample jobs
        sample_jobs = [
            {
                'title': 'Senior Python Developer',
                'description': 'We are looking for an experienced Python developer to join our team.',
                'requirements': '5+ years of Python experience, Django/Flask, REST APIs, PostgreSQL, Docker, AWS',
                'responsibilities': 'Develop and maintain web applications, write clean and efficient code',
                'category': JobCategory.objects.get(name='Software Development'),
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
                'category': JobCategory.objects.get(name='Software Development'),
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
                'category': JobCategory.objects.get(name='Design & Creative'),
                'job_type': 'full_time',
                'experience_level': 'mid',
                'location': 'Austin, TX',
                'remote_allowed': True,
                'salary_min': 85000,
                'salary_max': 130000,
                'currency': 'USD',
                'skills_required': 'UI/UX Design, Figma, Sketch, User Research, Prototyping',
                'status': 'active'
            },
            {
                'title': 'Data Scientist',
                'description': 'Join our data science team to extract insights from large datasets and build machine learning models.',
                'requirements': 'Python, Machine Learning, SQL, Data Analysis, Statistics, 3+ years experience',
                'responsibilities': 'Develop ML models, analyze data, create visualizations',
                'category': JobCategory.objects.get(name='Data Science'),
                'job_type': 'full_time',
                'experience_level': 'senior',
                'location': 'Boston, MA',
                'remote_allowed': True,
                'salary_min': 110000,
                'salary_max': 170000,
                'currency': 'USD',
                'skills_required': 'Python, Machine Learning, SQL, Pandas, NumPy, Scikit-learn',
                'status': 'active'
            },
            {
                'title': 'Product Manager',
                'description': "We're looking for a Product Manager to lead the development of our core products.",
                'requirements': '3+ years of product management experience, Agile/Scrum, strong communication skills',
                'responsibilities': 'Define product strategy, create roadmaps, work with engineering and design teams',
                'category': JobCategory.objects.get(name='Business & Management'),
                'job_type': 'full_time',
                'experience_level': 'mid',
                'location': 'Chicago, IL',
                'remote_allowed': True,
                'salary_min': 95000,
                'salary_max': 150000,
                'currency': 'USD',
                'skills_required': 'Product Management, Agile, Scrum, Roadmapping, User Stories',
                'status': 'active'
            }
        ]
        
        created_jobs = []
        for job_data in sample_jobs:
            job, created = Job.objects.get_or_create(
                title=job_data['title'],
                company=admin,
                defaults=job_data
            )
            if created:
                created_jobs.append(job.title)
        
        if created_jobs:
            self.stdout.write(self.style.SUCCESS(f'Created {len(created_jobs)} sample jobs'))
        else:
            self.stdout.write(self.style.SUCCESS('Sample jobs already exist'))
        
        self.stdout.write(self.style.SUCCESS('Successfully loaded sample data!'))
