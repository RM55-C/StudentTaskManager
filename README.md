# Student Task Manager

A web-based Student Task Manager developed using Django and SQLite.

The application allows students to create, manage, and track their tasks through a simple dashboard.

## Features

- User registration
- User login
- User logout
- Personal dashboard
- Add new tasks
- Edit existing tasks
- Delete tasks
- Mark tasks as completed
- Set task priority:
  - Low
  - Medium
  - High
- Set task due dates
- Automatic overdue task detection
- Display total number of tasks
- Display completed tasks
- Display pending tasks
- Display overdue tasks
- Display overall completion percentage
- User profile page

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS

## Project Structure

```text
StudentTaskManager/
│
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── tasks/
│   ├── migrations/
│   │   ├── __init__.py
│   │   ├── 0001_initial.py
│   │   └── 0002_task_due_date_task_priority.py
│   │
│   ├── static/
│   │   └── tasks/
│   │       └── style.css
│   │
│   ├── templates/
│   │   └── tasks/
│   │       ├── add_task.html
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       ├── edit_task.html
│   │       ├── login.html
│   │       ├── profile.html
│   │       └── register.html
│   │
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── .gitignore
├── manage.py
└── README.md
