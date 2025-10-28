# Django Songbook Project

This is a Django web application for managing a personal songbook collection.

## Project Structure
- Django backend with SQLite database
- User authentication and song management
- Bootstrap frontend with responsive design
- Virtual environment for dependency management

## Development Guidelines
- Follow Django best practices and PEP 8 style guidelines
- Use class-based views where appropriate
- Implement proper error handling and validation
- Write meaningful commit messages
- Test all functionality before committing

## Key Features
- Song catalog with search and filtering
- User accounts and authentication
- Song categorization and tagging
- Responsive web interface
- Export capabilities

## Setup Instructions
1. Activate virtual environment: `venv\Scripts\activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `python manage.py migrate`
4. Create superuser: `python manage.py createsuperuser`
5. Start development server: `python manage.py runserver`