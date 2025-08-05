# Open Source Job Portal

A comprehensive job portal website that connects job seekers with employers, built with Django REST Framework (backend) and React (frontend).

## ✨ Features

- **JWT Authentication**: Secure user authentication with JSON Web Tokens
- **Role-based Access Control**: Separate flows for job seekers and employers
- **Job Management**: Employers can create, edit, and manage job listings
- **Job Search & Filtering**: Advanced search with multiple filtering options
- **Application System**: Job seekers can apply and track applications
- **Employer Dashboard**: Manage jobs, view applications, and update status
- **Responsive Design**: Mobile-first approach for all devices

## 🛠 Tech Stack

- **Frontend**: React, React Router, Axios, Material-UI
- **Backend**: Django REST Framework, Django ORM
- **Authentication**: JWT (JSON Web Tokens)
- **Database**: SQLite (development), PostgreSQL (production)
- **API Documentation**: Built-in DRF Browsable API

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

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 14+
- pip (Python package manager)
- npm or yarn

### Backend Setup
1. Navigate to the backend directory
2. Create a virtual environment: `python -m venv venv`
3. Activate virtual environment:
   - Windows: `.\venv\Scripts\activate`
   - Unix/MacOS: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run migrations: `python manage.py migrate`
6. Create superuser: `python manage.py createsuperuser`
7. Start development server: `python manage.py runserver`

### Frontend Setup
1. Navigate to the frontend directory
2. Install dependencies: `npm install` or `yarn install`
3. Start development server: `npm start` or `yarn start`

## 🔌 API Endpoints

### Authentication
- `POST /api/token/` - Obtain JWT token (login)
- `POST /api/token/refresh/` - Refresh JWT token
- `POST /api/register/` - Register new user

### Jobs
- `GET /api/jobs/` - List all jobs
- `POST /api/jobs/` - Create new job (employer only)
- `GET /api/jobs/{id}/` - Get job details
- `PUT /api/jobs/{id}/` - Update job (employer only)
- `DELETE /api/jobs/{id}/` - Delete job (employer only)

### Applications
- `GET /api/applications/` - List user's applications
- `POST /api/jobs/{id}/apply/` - Apply for a job
- `GET /api/employer/applications/` - List job applications (employer)
- `PATCH /api/applications/{id}/` - Update application status (employer)

## 🤝 Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

## 📧 Contact

Your Name - [@your_twitter](https://twitter.com/your_username) - email@example.com

Project Link: [https://github.com/yourusername/job-portal](https://github.com/yourusername/job-portal)
