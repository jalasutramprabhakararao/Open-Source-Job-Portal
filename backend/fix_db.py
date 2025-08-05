import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal.settings')
django.setup()

def check_and_fix():
    from django.contrib.auth import get_user_model
    from accounts.models import EmployerProfile, JobSeekerProfile
    from jobs.models import JobCategory, Job
    
    User = get_user_model()
    
    print("🔍 Checking database state...")
    
    # 1. Check admin user
    try:
        admin = User.objects.get(username='admin')
        print("✅ Admin user exists")
    except User.DoesNotExist:
        print("❌ Admin user does not exist. Creating...")
        admin = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123',
            first_name='Admin',
            last_name='User',
            user_type='employer'
        )
        print("✅ Created admin user")
    
    # 2. Check employer profile for admin
    try:
        employer_profile = EmployerProfile.objects.get(user=admin)
        print("✅ Admin has an employer profile")
    except EmployerProfile.DoesNotExist:
        print("❌ Admin is missing employer profile. Creating...")
        employer_profile = EmployerProfile.objects.create(
            user=admin,
            company_name='Admin Company',
            company_description='Default admin company',
            company_website='https://example.com',
            company_size='1-10',
            industry='Technology',
            location='New York, NY'
        )
        print("✅ Created employer profile for admin")
    
    # 3. Create a job category if none exists
    if JobCategory.objects.count() == 0:
        print("⚠️ No job categories found. Creating default category...")
        category = JobCategory.objects.create(
            name='Software Development',
            description='Software development jobs'
        )
        print(f"✅ Created category: {category.name}")
    else:
        print(f"✅ Found {JobCategory.objects.count()} job categories")
    
    # 4. Create a sample job if none exists
    if Job.objects.count() == 0:
        print("⚠️ No jobs found. Creating sample job...")
        try:
            category = JobCategory.objects.first()
            job = Job.objects.create(
                title='Sample Job',
                description='This is a sample job for testing purposes.',
                requirements='Sample requirements',
                responsibilities='Sample responsibilities',
                company=admin,
                category=category,
                job_type='full_time',
                experience_level='mid',
                location='Remote',
                remote_allowed=True,
                status='active',
                skills_required='Sample skills'
            )
            print(f"✅ Created sample job: {job.title}")
        except Exception as e:
            print(f"❌ Failed to create sample job: {e}")
    else:
        print(f"✅ Found {Job.objects.count()} jobs")
    
    print("\n✨ Database verification complete!")

if __name__ == "__main__":
    check_and_fix()
