import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'job_portal.settings')
django.setup()

from accounts.models import User, EmployerProfile
from jobs.models import Job, JobCategory
from datetime import datetime, timedelta
import random

# Create sample job categories
categories_data = [
    'Software Development',
    'Data Science',
    'Marketing',
    'Sales',
    'Design',
    'Finance',
    'Human Resources',
    'Customer Support',
    'Operations',
    'Product Management'
]

# Create categories
categories = []
for cat_name in categories_data:
    category, created = JobCategory.objects.get_or_create(name=cat_name)
    categories.append(category)

# Create a sample employer if none exists
employer_user, created = User.objects.get_or_create(
    username='sampleemployer',
    defaults={
        'email': 'employer@example.com',
        'first_name': 'Sample',
        'last_name': 'Employer',
        'user_type': 'employer',
        'phone': '1234567890'
    }
)

if created:
    employer_user.set_password('password123')
    employer_user.save()

# Create employer profile if it doesn't exist
employer_profile, created = EmployerProfile.objects.get_or_create(
    user=employer_user,
    defaults={
        'company_name': 'TechCorp Solutions',
        'company_description': 'Leading technology solutions provider',
        'company_website': 'https://techcorp.com',
        'company_size': '100-500',
        'industry': 'Technology',
        'location': 'San Francisco, CA'
    }
)

# Sample job data
sample_jobs = [
    {
        'title': 'Senior Python Developer',
        'description': 'We are looking for an experienced Python developer to join our backend team. You will be responsible for developing scalable web applications using Django and Flask frameworks.',
        'requirements': 'Bachelor\'s degree in Computer Science, 5+ years Python experience, Django/Flask expertise, PostgreSQL knowledge',
        'job_type': 'full_time',
        'experience_level': 'senior',
        'salary_min': 90000,
        'salary_max': 130000,
        'location': 'San Francisco, CA',
        'category': 'Software Development'
    },
    {
        'title': 'Frontend React Developer',
        'description': 'Join our frontend team to build amazing user interfaces using React, TypeScript, and modern CSS frameworks. Work on cutting-edge web applications.',
        'requirements': 'Bachelor\'s degree, 3+ years React experience, TypeScript, CSS/SASS, Git knowledge',
        'job_type': 'full_time',
        'experience_level': 'mid',
        'salary_min': 70000,
        'salary_max': 100000,
        'location': 'Remote',
        'category': 'Software Development'
    },
    {
        'title': 'Data Scientist',
        'description': 'Analyze large datasets to extract meaningful insights and build predictive models. Work with machine learning algorithms and statistical analysis.',
        'requirements': 'Master\'s in Data Science/Statistics, Python/R, Machine Learning, SQL, 3+ years experience',
        'job_type': 'full_time',
        'experience_level': 'mid',
        'salary_min': 85000,
        'salary_max': 120000,
        'location': 'New York, NY',
        'category': 'Data Science'
    },
    {
        'title': 'Digital Marketing Manager',
        'description': 'Lead our digital marketing efforts including SEO, SEM, social media marketing, and content strategy. Drive brand awareness and customer acquisition.',
        'requirements': 'Bachelor\'s in Marketing, 4+ years digital marketing experience, Google Ads, SEO/SEM expertise',
        'job_type': 'full_time',
        'experience_level': 'mid',
        'salary_min': 60000,
        'salary_max': 85000,
        'location': 'Austin, TX',
        'category': 'Marketing'
    },
    {
        'title': 'UX/UI Designer',
        'description': 'Design intuitive and beautiful user interfaces for web and mobile applications. Collaborate with product and engineering teams.',
        'requirements': 'Bachelor\'s in Design, 3+ years UX/UI experience, Figma/Sketch, prototyping skills, portfolio required',
        'job_type': 'full_time',
        'experience_level': 'mid',
        'salary_min': 65000,
        'salary_max': 90000,
        'location': 'Seattle, WA',
        'category': 'Design'
    },
    {
        'title': 'DevOps Engineer',
        'description': 'Manage cloud infrastructure, CI/CD pipelines, and deployment processes. Ensure system reliability and scalability.',
        'requirements': 'Bachelor\'s degree, AWS/Azure experience, Docker/Kubernetes, CI/CD tools, 4+ years experience',
        'job_type': 'full_time',
        'experience_level': 'senior',
        'salary_min': 95000,
        'salary_max': 135000,
        'location': 'Denver, CO',
        'category': 'Software Development'
    },
    {
        'title': 'Sales Representative',
        'description': 'Drive revenue growth by identifying and closing new business opportunities. Build relationships with potential clients.',
        'requirements': 'Bachelor\'s degree, 2+ years sales experience, excellent communication skills, CRM experience',
        'job_type': 'full_time',
        'experience_level': 'junior',
        'salary_min': 45000,
        'salary_max': 70000,
        'location': 'Chicago, IL',
        'category': 'Sales'
    },
    {
        'title': 'Financial Analyst',
        'description': 'Analyze financial data, prepare reports, and support strategic decision-making. Work with budgets, forecasts, and financial models.',
        'requirements': 'Bachelor\'s in Finance/Accounting, Excel expertise, financial modeling, 2+ years experience',
        'job_type': 'full_time',
        'experience_level': 'junior',
        'salary_min': 55000,
        'salary_max': 75000,
        'location': 'Boston, MA',
        'category': 'Finance'
    },
    {
        'title': 'Product Manager',
        'description': 'Lead product strategy and roadmap development. Work cross-functionally with engineering, design, and marketing teams.',
        'requirements': 'MBA preferred, 5+ years product management experience, Agile/Scrum, analytical skills',
        'job_type': 'full_time',
        'experience_level': 'senior',
        'salary_min': 110000,
        'salary_max': 150000,
        'location': 'San Francisco, CA',
        'category': 'Product Management'
    },
    {
        'title': 'HR Generalist',
        'description': 'Support all aspects of human resources including recruitment, employee relations, benefits administration, and compliance.',
        'requirements': 'Bachelor\'s in HR/Business, 3+ years HR experience, SHRM certification preferred',
        'job_type': 'full_time',
        'experience_level': 'mid',
        'salary_min': 50000,
        'salary_max': 70000,
        'location': 'Atlanta, GA',
        'category': 'Human Resources'
    },
    {
        'title': 'Customer Success Manager',
        'description': 'Ensure customer satisfaction and retention. Help clients maximize value from our products and services.',
        'requirements': 'Bachelor\'s degree, 3+ years customer success experience, excellent communication, SaaS experience',
        'job_type': 'full_time',
        'experience_level': 'mid',
        'salary_min': 60000,
        'salary_max': 80000,
        'location': 'Remote',
        'category': 'Customer Support'
    },
    {
        'title': 'Machine Learning Engineer',
        'description': 'Build and deploy machine learning models at scale. Work with large datasets and cutting-edge ML technologies.',
        'requirements': 'Master\'s in CS/ML, Python, TensorFlow/PyTorch, 4+ years ML experience, cloud platforms',
        'job_type': 'full_time',
        'experience_level': 'senior',
        'salary_min': 120000,
        'salary_max': 160000,
        'location': 'San Francisco, CA',
        'category': 'Data Science'
    },
    {
        'title': 'Content Marketing Specialist',
        'description': 'Create engaging content across multiple channels. Develop content strategy and manage editorial calendar.',
        'requirements': 'Bachelor\'s in Marketing/Communications, 2+ years content marketing, SEO knowledge, writing skills',
        'job_type': 'full_time',
        'experience_level': 'junior',
        'salary_min': 45000,
        'salary_max': 60000,
        'location': 'Portland, OR',
        'category': 'Marketing'
    },
    {
        'title': 'iOS Developer',
        'description': 'Develop native iOS applications using Swift. Work on consumer-facing mobile apps with millions of users.',
        'requirements': 'Bachelor\'s in CS, 3+ years iOS development, Swift, Xcode, App Store deployment experience',
        'job_type': 'full_time',
        'experience_level': 'mid',
        'salary_min': 80000,
        'salary_max': 110000,
        'location': 'Los Angeles, CA',
        'category': 'Software Development'
    },
    {
        'title': 'Operations Manager',
        'description': 'Oversee daily operations and improve operational efficiency. Manage teams and optimize business processes.',
        'requirements': 'Bachelor\'s degree, 5+ years operations experience, leadership skills, process improvement',
        'job_type': 'full_time',
        'experience_level': 'senior',
        'salary_min': 75000,
        'salary_max': 100000,
        'location': 'Phoenix, AZ',
        'category': 'Operations'
    },
    {
        'title': 'Graphic Designer',
        'description': 'Create visual designs for digital and print media. Work on branding, marketing materials, and web graphics.',
        'requirements': 'Bachelor\'s in Graphic Design, 2+ years experience, Adobe Creative Suite, portfolio required',
        'job_type': 'full_time',
        'experience_level': 'junior',
        'salary_min': 40000,
        'salary_max': 55000,
        'location': 'Miami, FL',
        'category': 'Design'
    },
    {
        'title': 'Business Analyst',
        'description': 'Analyze business processes and requirements. Bridge the gap between business needs and technical solutions.',
        'requirements': 'Bachelor\'s in Business/IT, 3+ years BA experience, SQL, requirements gathering, Agile',
        'job_type': 'full_time',
        'experience_level': 'mid',
        'salary_min': 65000,
        'salary_max': 85000,
        'location': 'Dallas, TX',
        'category': 'Operations'
    },
    {
        'title': 'Quality Assurance Engineer',
        'description': 'Ensure software quality through manual and automated testing. Develop test plans and execute test cases.',
        'requirements': 'Bachelor\'s in CS/IT, 2+ years QA experience, test automation, Selenium, bug tracking tools',
        'job_type': 'full_time',
        'experience_level': 'junior',
        'salary_min': 50000,
        'salary_max': 70000,
        'location': 'Remote',
        'category': 'Software Development'
    },
    {
        'title': 'Social Media Manager',
        'description': 'Manage social media presence across all platforms. Create engaging content and grow online community.',
        'requirements': 'Bachelor\'s in Marketing, 2+ years social media experience, content creation, analytics tools',
        'job_type': 'full_time',
        'experience_level': 'junior',
        'salary_min': 40000,
        'salary_max': 55000,
        'location': 'Nashville, TN',
        'category': 'Marketing'
    },
    {
        'title': 'Database Administrator',
        'description': 'Manage and maintain database systems. Ensure data integrity, security, and optimal performance.',
        'requirements': 'Bachelor\'s in CS/IT, 4+ years DBA experience, SQL Server/Oracle/PostgreSQL, backup/recovery',
        'job_type': 'full_time',
        'experience_level': 'senior',
        'salary_min': 80000,
        'salary_max': 110000,
        'location': 'Minneapolis, MN',
        'category': 'Software Development'
    },
    {
        'title': 'Account Executive',
        'description': 'Manage key client accounts and drive revenue growth. Build long-term relationships with enterprise clients.',
        'requirements': 'Bachelor\'s degree, 4+ years account management, B2B sales experience, CRM proficiency',
        'job_type': 'full_time',
        'experience_level': 'mid',
        'salary_min': 70000,
        'salary_max': 95000,
        'location': 'Philadelphia, PA',
        'category': 'Sales'
    },
    {
        'title': 'Cybersecurity Analyst',
        'description': 'Monitor and protect IT infrastructure from security threats. Implement security measures and incident response.',
        'requirements': 'Bachelor\'s in Cybersecurity/IT, 3+ years security experience, CISSP/CEH certification preferred',
        'job_type': 'full_time',
        'experience_level': 'mid',
        'salary_min': 75000,
        'salary_max': 100000,
        'location': 'Washington, DC',
        'category': 'Software Development'
    },
    {
        'title': 'Technical Writer',
        'description': 'Create technical documentation, user guides, and API documentation. Work closely with engineering teams.',
        'requirements': 'Bachelor\'s in English/Technical Writing, 2+ years tech writing, API documentation, Markdown',
        'job_type': 'full_time',
        'experience_level': 'junior',
        'salary_min': 50000,
        'salary_max': 70000,
        'location': 'Remote',
        'category': 'Operations'
    },
    {
        'title': 'Full Stack Developer',
        'description': 'Work on both frontend and backend development. Build complete web applications from database to user interface.',
        'requirements': 'Bachelor\'s in CS, 4+ years full stack experience, React/Node.js, databases, REST APIs',
        'job_type': 'full_time',
        'experience_level': 'mid',
        'salary_min': 85000,
        'salary_max': 115000,
        'location': 'San Diego, CA',
        'category': 'Software Development'
    },
    {
        'title': 'Marketing Coordinator',
        'description': 'Support marketing campaigns and events. Assist with content creation, social media, and market research.',
        'requirements': 'Bachelor\'s in Marketing, 1+ years marketing experience, social media, event planning',
        'job_type': 'full_time',
        'experience_level': 'entry',
        'salary_min': 35000,
        'salary_max': 45000,
        'location': 'Orlando, FL',
        'category': 'Marketing'
    }
]

# Create jobs
created_jobs = 0
for job_data in sample_jobs:
    category = JobCategory.objects.get(name=job_data['category'])
    
    job, created = Job.objects.get_or_create(
        title=job_data['title'],
        company=employer_profile,
        defaults={
            'description': job_data['description'],
            'requirements': job_data['requirements'],
            'job_type': job_data['job_type'],
            'experience_level': job_data['experience_level'],
            'salary_min': job_data['salary_min'],
            'salary_max': job_data['salary_max'],
            'location': job_data['location'],
            'category': category,
            'status': 'active',
            'posted_date': datetime.now() - timedelta(days=random.randint(1, 30))
        }
    )
    
    if created:
        created_jobs += 1

print(f"Successfully created {created_jobs} sample jobs!")
print(f"Total jobs in database: {Job.objects.count()}")
