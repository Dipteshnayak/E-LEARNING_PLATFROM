# 🎓 E-Learning Platform

A full-featured Learning Management System (LMS) built with Django 5, Bootstrap 5, and MySQL.

Developed as a college final-year project.

---

## Table of Contents

1. [Features](#features)
2. [Technology Stack](#technology-stack)
3. [Prerequisites](#prerequisites)
4. [Installation](#installation)
5. [Running the Application](#running-the-application)
6. [Project Structure](#project-structure)
7. [User Roles](#user-roles)
8. [Development Phases](#development-phases)

---

## Features

- **Student Module**: Browse courses, enroll, watch lessons, attempt quizzes, submit assignments, track progress.
- **Instructor Module**: Create and manage courses, upload materials, create quizzes, review submissions.
- **Admin Module**: Manage users, approve instructors, oversee all content.
- Role-based access control (RBAC)
- Secure authentication with Django's built-in auth
- Responsive design with Bootstrap 5

---

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript, Bootstrap 5 |
| Backend | Python 3.14, Django 5.1 |
| REST API | Django REST Framework 3.15 |
| Database | MySQL 8.0 |
| MySQL Driver | PyMySQL (pure Python) |
| Auth | Django built-in authentication |

---

## Prerequisites

- Python 3.10+ installed
- MySQL 8.0 running (MySQL80 service)
- Git

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/elearning-platform.git
cd elearning-platform
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the MySQL database

**Option A** — Run the interactive Python setup script:
```bash
python docs/setup_database.py
```
This will prompt for your MySQL root password and create `elearning_db` and `elearning_user`.

**Option B** — Run the SQL script in MySQL Workbench:
Open `docs/create_database.sql` and execute it as the root user.

### 4. Configure environment variables

Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

Edit `.env` and confirm:
- `DB_PASSWORD` matches what you set in step 3 (`ELearn@2024#Secure` by default)
- `SECRET_KEY` is changed to a unique random string for production

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create a superuser (admin account)

```bash
python manage.py createsuperuser
```

### 7. Collect static files (for production only)

```bash
python manage.py collectstatic
```

---

## Running the Application

```bash
python manage.py runserver
```

Then open: http://127.0.0.1:8000/

Django Admin: http://127.0.0.1:8000/admin/

---

## Project Structure

```
E-LEARNING PLATFORM/
├── elearning/              ← Django project (settings, urls, wsgi)
│   └── settings/
│       ├── base.py         ← Shared settings
│       ├── development.py  ← Dev settings (DEBUG=True)
│       └── production.py   ← Prod settings
├── apps/
│   ├── accounts/           ← Custom User + profiles
│   ├── courses/            ← Category, Course, Module, Lesson, Enrollment
│   ├── resources/          ← LearningResource uploads
│   ├── quizzes/            ← Quiz, Question, Option, QuizAttempt
│   ├── assignments/        ← Assignment, Submission
│   └── progress/           ← Progress tracking
├── templates/              ← Global HTML templates
├── static/                 ← CSS, JS, images
├── media/                  ← User-uploaded files (gitignored)
├── docs/                   ← SQL scripts and documentation
├── fixtures/               ← Demo seed data
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## User Roles

| Role | Description |
|---|---|
| **Student** | Browse, enroll, learn, attempt quizzes and assignments |
| **Instructor** | Create courses, upload content, manage assessments |
| **Administrator** | Manage all users and content via admin panel |

---

## Development Phases

| Phase | Status | Description |
|---|---|---|
| Phase 1 | ✅ Complete | Setup, models, migrations |
| Phase 2 | 🔄 Next | Auth, registration, profiles, RBAC |
| Phase 3 | ⏳ Planned | Course CRUD, modules, lessons, enrollment |
| Phase 4 | ⏳ Planned | Learning interface, resources |
| Phase 5 | ⏳ Planned | Quizzes, assignments, results |
| Phase 6 | ⏳ Planned | Progress tracking, dashboards |
| Phase 7 | ⏳ Planned | Admin panel, testing, responsive design |
| Phase 8 | ⏳ Planned | Deployment, documentation |

---

## License

For educational use only — College final-year project.

