# Contributing to Open Source Job Portal

Thank you for your interest in contributing to the Open Source Job Portal! This document provides guidelines and information for contributors.

## Getting Started

### Prerequisites
- Python 3.8+
- Node.js 14+
- Git

### Development Setup

1. **Fork and Clone the Repository**
   ```bash
   git clone https://github.com/jalasutramprabhakararao/Open-Source-Job-Portal.git
   cd Open-Source-Job-Portal
   ```

2. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   npm start
   ```

## How to Contribute

### Reporting Issues
- Use the GitHub issue tracker
- Provide detailed information about the bug or feature request
- Include steps to reproduce for bugs
- Use appropriate labels

### Pull Requests
1. Create a new branch for your feature/fix
2. Make your changes
3. Test your changes thoroughly
4. Update documentation if needed
5. Submit a pull request with a clear description

### Code Style Guidelines

#### Python (Django)
- Follow PEP 8
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Write unit tests for new features

#### JavaScript (React)
- Use ES6+ features
- Follow React best practices
- Use functional components with hooks
- Add PropTypes or TypeScript for type checking

#### General
- Write clear, concise commit messages
- Keep commits atomic and focused
- Update README if adding new features

## Development Guidelines

### API Development
- Follow RESTful principles
- Use appropriate HTTP status codes
- Implement proper error handling
- Add API documentation

### Frontend Development
- Ensure responsive design
- Follow accessibility guidelines
- Optimize for performance
- Test across different browsers

### Database Changes
- Create Django migrations for model changes
- Test migrations thoroughly
- Consider backward compatibility

## Testing

### Backend Testing
```bash
cd backend
python manage.py test
```

### Frontend Testing
```bash
cd frontend
npm test
```

## Feature Requests

We welcome feature requests! Please:
1. Check if the feature already exists
2. Create an issue with detailed description
3. Explain the use case and benefits
4. Be open to discussion and feedback

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Maintain a positive environment

## Questions?

If you have questions about contributing, feel free to:
- Open an issue for discussion
- Contact the maintainers
- Join our community discussions

Thank you for contributing to making job searching and hiring better for everyone!
