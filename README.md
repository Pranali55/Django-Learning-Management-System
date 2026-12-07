# LearnHub — Learning Management System

A Django + PostgreSQL web application for course publishing, student enrollment, lesson delivery, learning progress tracking and quizzes.

## Features
- User registration, login and logout
- Course catalogue with categories and difficulty levels
- Instructor-owned course creation and lesson management
- Student course enrollment
- Preview lessons and enrolled-only lesson access
- Mark lessons complete and view progress on dashboard
- Multiple-choice quizzes with score and pass/fail result
- Django admin for managing courses, lessons, quizzes and records
- PostgreSQL persistence
- Responsive HTML/CSS interface
- Automated tests for the main learning flows

## Technology
Python 3.11+, Django 5.1+, PostgreSQL 16, psycopg 3, Django ORM, HTML, CSS.

## Windows setup (local PostgreSQL)
### 1. Install prerequisites
- Install Python 3.11 or later.
- Install PostgreSQL 16 and pgAdmin.
- Optional: install VS Code.

### 2. Create database and user
Open pgAdmin Query Tool as a database administrator and run:

```sql
CREATE USER lms_user WITH PASSWORD 'change-this-password' CREATEDB;
CREATE DATABASE learning_management OWNER lms_user;
```

If the user or database already exists, reuse it and update the `.env` values.

### 3. Set up the project
Extract the ZIP, open the folder in VS Code, and run in PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If Python 3.11 is not installed, check versions with `py --list` and use an installed supported version.

### 4. Configure environment variables
For a quick PowerShell session:

```powershell
$env:DJANGO_SECRET_KEY = "local-development-key-change-before-deployment"
$env:DJANGO_DEBUG = "True"
$env:POSTGRES_DB = "learning_management"
$env:POSTGRES_USER = "lms_user"
$env:POSTGRES_PASSWORD = "change-this-password"
$env:POSTGRES_HOST = "localhost"
$env:POSTGRES_PORT = "5432"
```

Or copy `.env.example` to `.env`. The settings file reads environment variables directly; if using `.env`, load it in PowerShell before starting:

```powershell
Get-Content .env | ForEach-Object {
  if ($_ -match '^\s*([^#][^=]+)=(.*)$') {
    [Environment]::SetEnvironmentVariable($matches[1].Trim(), $matches[2].Trim(), "Process")
  }
}
```

### 5. Apply migrations and create an admin user

```powershell
python manage.py migrate
python manage.py createsuperuser
```

### 6. Start the server

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000

Admin: http://127.0.0.1:8000/admin

## Easiest setup with Docker Desktop
If Docker Desktop is installed and running:

```powershell
docker compose up --build
```

Open http://127.0.0.1:8000. The compose file starts PostgreSQL and runs migrations automatically. Create an admin user in another terminal:

```powershell
docker compose exec web python manage.py createsuperuser
```

Stop with `Ctrl+C`, then `docker compose down`. To delete the database volume as well, use `docker compose down -v` (this permanently deletes the stored data).

## First-use walkthrough
1. Register a normal account.
2. Log in and choose **Create Course**.
3. Add a title, description, category and level.
4. Open the course page and choose **Add lesson**.
5. Create a second account to act as a student.
6. Enroll in the course, open lessons and mark them complete.
7. Use Django admin to create a quiz, questions and answer choices.

## Tests

Run Django's test runner:

```powershell
python manage.py test
```

The test suite checks course visibility, enrollment, lesson completion and access control. Tests use Django's test database configured through the active database settings, so PostgreSQL must be available.

## GitHub upload
Create an empty public or private GitHub repository named `Django-Learning-Management-System`. Do not initialize it with a README, .gitignore or license.

```powershell
git init
git add .
git commit -m "Initial commit: Django Learning Management System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Django-Learning-Management-System.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

### Suggested repository description
> Full-stack Learning Management System built with Django and PostgreSQL. Supports course publishing, student enrollment, lesson delivery, learning progress tracking, quizzes and instructor dashboards.

Suggested topics: `Python`, `Django`, `PostgreSQL`, `Learning-Management-System`, `LMS`, `Django-ORM`, `Web-Development`, `Education-Technology`.

## Production checklist
This is a portfolio starter, not a production-hardened LMS. Before deployment:
- Set `DJANGO_DEBUG=False`, a strong secret key and exact allowed hosts.
- Configure HTTPS, secure cookies, CSRF trusted origins and production static-file serving.
- Add role-based instructor/student permissions and moderation workflows.
- Add database backups, logging, monitoring and schema migration review.
- Add rate limiting, email verification, password reset email configuration and privacy/retention controls.
- Review user-generated course content and external video URL handling.
