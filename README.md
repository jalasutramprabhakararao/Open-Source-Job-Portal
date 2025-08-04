# Open Source Job Portal

A comprehensive job portal website that connects job seekers with employers, built with Django (backend) and React (frontend).

## Features

- **User Authentication**: Registration and login for job seekers and employers
- **Job Management**: Employers can create, edit, and manage job listings
- **Job Search**: Advanced search and filtering capabilities for job seekers
- **Application System**: Job seekers can apply for jobs and track applications
- **User Dashboards**: Separate dashboards for job seekers and employers
- **User Profiles**: Detailed profiles with skills, experience, and contact information
- **Responsive Design**: Mobile-friendly interface

## Tech Stack

- **Frontend**: React, HTML5, CSS3, JavaScript
- **Backend**: Django, Django REST Framework
- **Database**: SQLite (development), PostgreSQL (production)
- **Authentication**: Django's built-in authentication system

## Project Structure

```
job-portal/
├── backend/                 # Django backend
│   ├── job_portal/         # Main Django project
│   ├── accounts/           # User authentication app
│   ├── jobs/              # Job listings app
│   ├── applications/      # Job applications app
│   └── requirements.txt   # Python dependencies
├── frontend/              # React frontend
│   ├── src/
│   ├── public/
│   └── package.json
└── README.md
```

## Installation

### Backend Setup
1. Navigate to the backend directory
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `python manage.py migrate`
4. Create superuser: `python manage.py createsuperuser`
5. Start server: `python manage.py runserver`

### Frontend Setup
1. Navigate to the frontend directory
2. Install dependencies: `npm install`
3. Start development server: `npm start`

## Contributing

This is an open-source project. Contributions are welcome!

## License

MIT License
