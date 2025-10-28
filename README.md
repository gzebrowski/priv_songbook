# Django Songbook Project

A Django web application for managing a personal songbook collection.

## Features

- Song catalog with search and filtering capabilities
- User authentication and authorization
- Song categorization and tagging
- Responsive Bootstrap-based interface
- Export capabilities for songbooks

## Setup Instructions

### Prerequisites
- Python 3.11 or higher
- Virtual environment support

### Installation

1. **Clone and navigate to the project directory**
   ```bash
   cd h:\160\programowanie\priv_songbook
   ```

2. **Activate the virtual environment**
   ```bash
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

The application will be available at `http://127.0.0.1:8000/`

## Project Structure

```
priv_songbook/
├── songbook/           # Django project settings
├── songcatalog/        # Main app for song management
├── venv/              # Virtual environment
├── manage.py          # Django management script
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Collecting Static Files
```bash
python manage.py collectstatic
```

## Technologies Used

- **Backend**: Django 5.x
- **Database**: SQLite (development)
- **Frontend**: Bootstrap, HTML5, CSS3, JavaScript
- **Image Processing**: Pillow

## Contributing

1. Follow Django best practices and PEP 8 style guidelines
2. Use class-based views where appropriate
3. Implement proper error handling and validation
4. Write meaningful commit messages
5. Test all functionality before committing

## License

This project is for personal use.