# Student Task Manager

A web-based Student Task Manager built using Django and SQLite.

This application helps students create, manage, organize, and track their daily tasks through a simple and user-friendly dashboard.

## Features

- User registration and login
- Secure logout
- Personal student dashboard
- Add new tasks
- Edit existing tasks
- Delete tasks
- Mark tasks as completed
- Task priority levels:
  - Low
  - Medium
  - High
- Task due dates
- Automatic overdue task detection
- Search tasks by title
- Filter tasks by status
- Filter tasks by priority
- Overall task completion percentage
- Task statistics dashboard
- User profile page
- Responsive and clean user interface

## Technologies Used

- Python
- Django
- SQLite
- HTML5
- CSS3

## Project Structure

```text
StudentTaskManager/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tasks/
│   ├── migrations/
│   ├── static/
│   │   └── tasks/
│   │       └── style.css
│   │
│   ├── templates/
│   │   └── tasks/
│   │       ├── base.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── dashboard.html
│   │       ├── add_task.html
│   │       ├── edit_task.html
│   │       └── profile.html
│   │
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── manage.py
├── .gitignore
└── README.md
