import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal.settings')
django.setup()

def verify_database():
    from django.db import connection
    from django.db.utils import OperationalError
    
    # Test database connection
    try:
        connection.ensure_connection()
        print("✅ Database connection successful")
    except OperationalError as e:
        print(f"❌ Database connection failed: {e}")
        return False
    
    # Check if tables exist
    try:
        from django.db import connection
        table_list = connection.introspection.table_names()
        print("\n📋 Database tables:")
        for table in table_list:
            print(f"- {table}")
    except Exception as e:
        print(f"❌ Error listing tables: {e}")
        return False
    
    return True

def create_sample_job():
    try:
        from django.contrib.auth import get_user_model
        from jobs.models import Job, JobCategory
        from accounts.models import EmployerProfile
        
        print("\n👤 Checking admin user...")
        User = get_user_model()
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
            print("✅ Created admin user")
        else:
            print("ℹ️ Admin user already exists")
        
        print("\n🏢 Checking employer profile...")
        profile, created = EmployerProfile.objects.get_or_create(
            user=admin,
            defaults={
                'company_name': 'Admin Company',
                'company_description': 'Default company',
                'company_website': 'https://example.com',
                'company_size': '1-10',
                'industry': 'Technology',
                'location': 'New York, NY'
            }
        )
        if created:
            print("✅ Created employer profile")
        else:
            print("ℹ️ Employer profile already exists")
        
        print("\n📝 Creating sample job category...")
        category, created = JobCategory.objects.get_or_create(
            name='Software Development',
            defaults={'description': 'Software development jobs'}
        )
        if created:
            print("✅ Created job category")
        else:
            print("ℹ️ Job category already exists")
        
        print("\n💼 Creating sample job...")
        job, created = Job.objects.get_or_create(
            title='Senior Python Developer',
            company=admin,
            defaults={
                'description': 'We are looking for an experienced Python developer.',
                'requirements': '5+ years of Python, Django, REST APIs',
                'responsibilities': 'Develop and maintain web applications',
                'category': category,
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
        if created:
            print("✅ Created sample job")
            print(f"   Title: {job.title}")
            print(f"   Company: {job.company.username}")
            print(f"   Status: {job.status}")
        else:
            print("ℹ️ Sample job already exists")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🔍 Verifying database...")
    if verify_database():
        print("\n🚀 Creating sample data...")
        if create_sample_job():
            print("\n✨ Verification completed successfully!")
        else:
            print("\n❌ Failed to create sample data")
    else:
        print("\n❌ Database verification failed")
