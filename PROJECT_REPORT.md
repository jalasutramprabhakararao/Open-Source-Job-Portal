# Open Source Job Portal - Project Report

## 1. Cover Page

**Project Title:** Open Source Job Portal  
**Student Name:** [Your Name]  
**Course Name:** [Course Name]  
**Instructor's Name:** [Instructor's Name]  
**Submission Date:** August 4, 2024  
**GitHub Repository:** https://github.com/jalasutramprabhakararao/Open-Source-Job-Portal.git

---

## 2. Introduction

The Open Source Job Portal is a web application that connects job seekers with employers. This project creates a platform for job seekers to find job opportunities suited to their skills and experience. It allows employers to post job listings and manage applications easily.

### Project Goals:
- Build a user-friendly job portal with distinct interfaces for job seekers and employers
- Implement secure user authentication and authorization systems
- Provide improved job search and filtering features
- Enable a smooth job application process
- Offer dashboards for both user types
- Ensure responsive design across all devices

### Technologies Used:
- **Frontend:** React.js, HTML5, CSS3, JavaScript, Tailwind CSS
- **Backend:** Django, Django REST Framework
- **Database:** SQLite (development), PostgreSQL (production ready)
- **Authentication:** JWT (JSON Web Tokens)
- **Additional Libraries:** Axios, React Query, React Router, Lucide React Icons

---

## 3. Project Structure

```
job-portal/
├── backend/                     # Django Backend
│   ├── job_portal/             # Main Django project
│   │   ├── __init__.py
│   │   ├── settings.py         # Project settings
│   │   ├── urls.py             # Main URL configuration
│   │   ├── wsgi.py             # WSGI configuration
│   │   └── asgi.py             # ASGI configuration
│   ├── accounts/               # User authentication app
│   │   ├── models.py           # User, JobSeekerProfile, EmployerProfile
│   │   ├── views.py            # Authentication views
│   │   ├── serializers.py      # API serializers
│   │   ├── urls.py             # App URLs
│   │   └── admin.py            # Admin configuration
│   ├── jobs/                   # Job listings app
│   │   ├── models.py           # Job, JobCategory models
│   │   ├── views.py            # Job CRUD operations
│   │   ├── serializers.py      # Job serializers
│   │   ├── filters.py          # Job filtering logic
│   │   ├── urls.py             # Job URLs
│   │   └── admin.py            # Job admin
│   ├── applications/           # Job applications app
│   │   ├── models.py           # Application, ApplicationStatusHistory
│   │   ├── views.py            # Application management
│   │   ├── serializers.py      # Application serializers
│   │   ├── urls.py             # Application URLs
│   │   └── admin.py            # Application admin
│   ├── manage.py               # Django management script
│   └── requirements.txt        # Python dependencies
├── frontend/                   # React Frontend
│   ├── public/
│   │   ├── index.html          # Main HTML template
│   │   └── manifest.json       # PWA manifest
│   ├── src/
│   │   ├── components/         # Reusable components
│   │   │   ├── auth/           # Authentication components
│   │   │   ├── common/         # Common UI components
│   │   │   └── layout/         # Layout components
│   │   ├── contexts/           # React contexts
│   │   │   └── AuthContext.js  # Authentication context
│   │   ├── pages/              # Page components
│   │   │   ├── Home.js         # Landing page
│   │   │   ├── Jobs.js         # Job listings
│   │   │   ├── JobDetail.js    # Job details
│   │   │   ├── Login.js        # Login page
│   │   │   ├── Register.js     # Registration page
│   │   │   ├── Dashboard.js    # User dashboard
│   │   │   ├── Profile.js      # User profile
│   │   │   ├── CreateJob.js    # Job creation
│   │   │   ├── MyJobs.js       # Employer job management
│   │   │   └── MyApplications.js # Job seeker applications
│   │   ├── App.js              # Main app component
│   │   ├── index.js            # App entry point
│   │   └── index.css           # Global styles
│   ├── package.json            # Node.js dependencies
│   ├── tailwind.config.js      # Tailwind configuration
│   └── postcss.config.js       # PostCSS configuration
└── README.md                   # Project documentation
```

---

## 4. Technical Stack

### Backend Technologies:
- **Django 4.2.7:** Web framework for rapid development
- **Django REST Framework 3.14.0:** API development toolkit
- **Django CORS Headers:** Cross-origin resource sharing
- **Django Filter:** Advanced filtering features
- **SimpleJWT:** JWT authentication implementation
- **Pillow:** Image processing for file uploads

### Frontend Technologies:
- **React 18.2.0:** JavaScript library for user interfaces
- **React Router DOM:** Client-side routing
- **Axios:** HTTP client for API requests
- **React Query:** Data fetching and caching
- **React Hook Form:** Form handling and validation
- **Tailwind CSS:** Utility-first CSS framework
- **Lucide React:** Modern icon library
- **React Toastify:** Toast notifications

### Development Tools:
- **PostCSS:** CSS processing
- **Autoprefixer:** CSS vendor prefixing
- **React Scripts:** Build and development tools

---

## 5. Features and Functionalities

### 5.1 User Authentication System
- **User Registration:** Separate sign-up processes for job seekers and employers
- **User Login:** Secure authentication with JWT tokens
- **Password Security:** Password validation and secure storage
- **User Types:** Role-based access control (Job Seeker/Employer)
- **Profile Management:** Detailed user profiles with relevant information

### 5.2 Job Management (Employer Features)
- **Job Creation:** Detailed job posting interface with necessary fields
- **Job Categories:** Organized job categorization system
- **Job Types:** Support for Full-time, Part-time, Contract, Internship, Freelance
- **Experience Levels:** Entry, Mid, Senior, Executive level positions
- **Salary Information:** Flexible salary range specification
- **Remote Work:** Options for remote work and location flexibility
- **Application Deadlines:** Customizable application deadlines
- **Job Status Management:** Tracking of active, closed, and filled job statuses

### 5.3 Job Search and Discovery (Job Seeker Features)
- **Advanced Search:** Keyword-based job search by titles and descriptions
- **Location Filtering:** Job filtering by geographical area
- **Category Filtering:** Filtering by job category
- **Experience Level Filtering:** Filtering by required experience
- **Job Type Filtering:** Filtering by employment type
- **Remote Work Filtering:** Filtering for remote jobs
- **Salary Range Filtering:** Filtering by salary range
- **Pagination:** Efficient listing of jobs 
- **Job Details:** Detailed job pages with comprehensive information

### 5.4 Application Management
- **Job Applications:** Streamlined application process with cover letters
- **Resume Upload:** Ability to upload resumes and documents
- **Application Tracking:** Real-time tracking of application status
- **Application History:** Complete application history
- **Status Updates:** Pending, Reviewed, Shortlisted, Interviewed, Accepted, Rejected
- **Employer Application Review:** Tools for the employer to manage applications

### 5.5 Dashboard and Analytics
- **Job Seeker Dashboard:** Statistics on applications and recent activity
- **Employer Dashboard:** Metrics for job postings and application analytics
- **Quick Actions:** Easy access to common tasks
- **Recent Activity:** Timeline of recent actions and updates
- **Statistics:** Detailed statistics for both user types

### 5.6 User Profiles
- **Job Seeker Profiles:** Skills, experience, education, portfolio links
- **Employer Profiles:** Company information, description, industry details
- **Profile Pictures/Logos:** Ability to upload images
- **Contact Information:** Professional contact details
- **Social Links:** Integration of LinkedIn, GitHub, and portfolio websites

### 5.7 Responsive Design
- **Mobile-First Design:** Optimized for mobile devices
- **Tablet Compatibility:** Smooth experience on tablets
- **Desktop Optimization:** Comprehensive desktop interface
- **Cross-Browser Support:** Compatibility with modern browsers
- **Accessibility:** Design principles compliant with WCAG standards

---

## 6. Screenshots and Visuals

### 6.1 Home Page
The landing page showcases a hero section featuring job search functionality, a display of statistics, and recent job postings. The design is clean and professional, clearly directing both job seekers and employers.

### 6.2 Job Listings Page
The job listings page includes an advanced search and filtering interface with job cards that display vital information, such as company, location, salary, and job type. Pagination and sorting options enhance the user experience.

### 6.3 Job Detail Page
The job detail page presents comprehensive information about the job, including company details, requirements, responsibilities, and the application interface. The layout is organized and user-friendly.

### 6.4 User Dashboard
The personalized dashboard displays relevant statistics, recent activity, and quick-action buttons. It features different layouts for job seekers and employers based on their needs.

### 6.5 Registration/Login Pages
The registration and login pages feature clean, user-friendly forms that include proper validation and error handling. There are distinct registration flows for different user types.

### 6.6 Profile Management
The profile management section offers extensive editing capabilities with form validation and file upload options for both job seekers and employers.

---

## 7. Database Structure

### 7.1 User Management
```sql
User (extends Django AbstractUser)
├── user_type (job_seeker/employer)
├── phone
├── profile_picture
├── created_at
└── updated_at

JobSeekerProfile
├── user (OneToOne → User)
├── bio
├── skills
├── experience_years
├── education
├── resume
├── location
├── website
├── linkedin
└── github

EmployerProfile
├── user (OneToOne → User)
├── company_name
├── company_description
├── company_website
├── company_size
├── industry
├── location
└── logo
```

### 7.2 Job Management
```sql
JobCategory
├── name
└── description

Job
├── title
├── description
├── requirements
├── responsibilities
├── company (ForeignKey → User)
├── category (ForeignKey → JobCategory)
├── job_type
├── experience_level
├── location
├── remote_allowed
├── salary_min/max
├── currency
├── skills_required
├── application_deadline
├── status
├── created_at
└── updated_at
```

### 7.3 Application Management
```sql
Application
├── job (ForeignKey → Job)
├── applicant (ForeignKey → User)
├── cover_letter
├── resume
├── status
├── applied_at
├── updated_at
└── employer_notes

ApplicationStatusHistory
├── application (ForeignKey → Application)
├── old_status
├── new_status
├── changed_by (ForeignKey → User)
├── changed_at
└── notes
```

### 7.4 Database Relationships
- **One-to-One:** User ↔ JobSeekerProfile, User ↔ EmployerProfile
- **One-to-Many:** User → Jobs, Job → Applications, JobCategory → Jobs
- **Many-to-One:** Applications → User (applicant), Applications → Job

---

## 8. Challenges Faced

### 8.1 Authentication and Authorization
**Challenge:** Implement role-based access control with JWT tokens while ensuring security.  
**Solution:** Built a custom authentication system with Django REST Framework's SimpleJWT and established role-based permissions along with protected routes in React.

### 8.2 File Upload Management
**Challenge:** Managing file uploads for resumes, profile pictures, and company logos.  
**Solution:** Used Django's file handling system with proper validation and storage configuration, along with frontend file upload components.

### 8.3 Complex Filtering System
**Challenge:** Creating an advanced job search system with multiple filter criteria.  
**Solution:** Implemented Django Filter with custom classes and created a sophisticated filtering interface on the frontend.

### 8.4 Real-time Application Status Updates
**Challenge:** Keeping track of application status changes and maintaining a history of updates.  
**Solution:** Created an ApplicationStatusHistory model that automatically tracks status changes with timestamps.

### 8.5 Responsive Design Implementation
**Challenge:** Ensuring a consistent user experience across various device sizes.  
**Solution:** Utilized Tailwind CSS with a mobile-first approach and performed extensive tests across different screen sizes.

### 8.6 State Management
**Challenge:** Handling complex application state across multiple components.  
**Solution:** Leveraged React Context for managing authentication state and used React Query for server-side state management.

---

## 9. Conclusion

The Open Source Job Portal project successfully shows the implementation of a full-stack web application using modern technologies. It meets all specified requirements.

### Key Achievements:
1. **Complete User Management:** Secure authentication with role-based access
2. **Comprehensive Job Management:** Full CRUD operations for postings with advanced features
3. **Advanced Search Capabilities:** Multi-criteria filtering and searching
4. **Application Workflow:** Complete process from submission to status tracking
5. **Professional UI/UX:** Modern, responsive design with excellent usability
6. **Scalable Architecture:** Well-structured codebase that follows best practices
7. **Security Implementation:** Robust authentication, authorization, and data validation

### Learning Outcomes:
- **Full-Stack Development:** Gained experience in frontend and backend development
- **API Design:** Learned RESTful API design principles and their implementation
- **Database Design:** Understanding of relational database design and optimization
- **Modern React Patterns:** Familiarity with hooks, Context API, and current React practices
- **Authentication Systems:** Experience with JWT implementation and security best practices
- **Responsive Design:** Applied a mobile-first design approach and ensured cross-device compatibility

### Future Enhancements:
- Real-time notifications system
- Enhanced analytics and reporting
- Integration with external job boards
- Video interview scheduling
- Skills assessment tools
- Company verification system
- Advanced search utilizing AI/ML recommendations

This project showcases proficiency in modern web development technologies and lays a solid foundation for further improvements and deployment in production environments.

---

## 10. GitHub Repository

**Repository URL:** https://github.com/jalasutramprabhakararao/Open-Source-Job-Portal.git

### Repository Contents:
- Complete source code for both frontend and backend
- Detailed README with setup instructions
- Requirements files for easy dependency installation
- Project documentation and API guides
- Database schema and migration files
- Configuration files for development and production

### Setup Instructions:
1. Clone the repository
2. Set up a Python virtual environment
3. Install backend dependencies: `pip install -r backend/requirements.txt`
4. Run Django migrations: `python manage.py migrate`
5. Install frontend dependencies: `npm install`
6. Start the backend server: `python manage.py runserver`
7. Start the frontend development server: `npm start`

The project is designed for easy deployment and maintenance, with a clear separation of concerns and thorough documentation for future developers and contributors.