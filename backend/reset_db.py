import os
import sys
import django
from django.core.management import call_command

def reset_database():
    # Set up Django environment
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal.settings')
    django.setup()
    
    print("🚀 Starting database reset...")
    
    # 1. Remove the existing database file
    db_path = os.path.join(os.getcwd(), 'db.sqlite3')
    if os.path.exists(db_path):
        print("🗑️  Removing existing database...")
        os.remove(db_path)
    
    # 2. Run migrations
    print("🔄 Running migrations...")
    call_command('makemigrations')
    call_command('migrate')
    
    # 3. Create superuser
    print("👤 Creating superuser...")
    call_command('createsuperuser', 
                '--username=admin',
                '--email=admin@example.com',
                '--noinput')
    
    # Set password for the superuser
    from django.contrib.auth import get_user_model
    User = get_user_model()
    admin = User.objects.get(username='admin')
    admin.set_password('admin123')
    admin.first_name = 'Admin'
    admin.last_name = 'User'
    admin.user_type = 'employer'
    admin.save()
    
    # 4. Create employer profile
    from accounts.models import EmployerProfile
    print("🏢 Creating employer profile...")
    EmployerProfile.objects.create(
        user=admin,
        company_name='Admin Company',
        company_description='Default admin company',
        company_website='https://example.com',
        company_size='1-10',
        industry='Technology',
        location='New York, NY'
    )
    
    # 5. Create a job category
    from jobs.models import JobCategory, Job
    print("🏷️  Creating job categories...")
    category = JobCategory.objects.create(
        name='Software Development',
        description='Software development jobs'
    )
    
    # 6. Create a sample job
    print("💼 Creating sample job...")
    Job.objects.create(
        title='Senior Python Developer',
        description='We are looking for an experienced Python developer.',
        requirements='5+ years of Python, Django, REST APIs',
        responsibilities='Develop and maintain web applications',
        company=admin,
        category=category,
        job_type='full_time',
        experience_level='senior',
        location='Remote',
        remote_allowed=True,
        salary_min=100000,
        salary_max=150000,
        currency='USD',
        skills_required='Python, Django, REST',
        status='active'
    )
    
    print("\n✨ Database reset complete!")
    print("You can now log in to the admin with:")
    print("  Username: admin")
    print("  Password: admin123")

if __name__ == "__main__":
    confirm = input("This will delete all data in the database. Are you sure? (yes/no): ")
    if confirm.lower() == 'yes':
        reset_database()
    else:
        print("Database reset cancelled.")
        sys.exit(0)
