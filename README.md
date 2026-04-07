# To-Do List Web Application

A beginner-friendly Django project with user authentication and full task CRUD functionality.

## Features

- User registration, login, and logout
- Each user can only see and manage their own tasks
- Create, update, delete, and toggle task completion
- Bootstrap 5 responsive interface
- Django messages for user feedback

## Project Structure

```text
djangoAssign/
|-- manage.py
|-- README.md
|-- requirements.txt
|-- todo_project/
|   |-- __init__.py
|   |-- asgi.py
|   |-- settings.py
|   |-- urls.py
|   `-- wsgi.py
|-- tasks/
|   |-- __init__.py
|   |-- admin.py
|   |-- apps.py
|   |-- forms.py
|   |-- models.py
|   |-- urls.py
|   |-- views.py
|   `-- migrations/
|       `-- __init__.py
`-- templates/
    |-- base.html
    |-- login.html
    |-- register.html
    |-- task_form.html
    `-- task_list.html
```

## Setup Commands

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser after the server starts.

## Optional Admin Access

```bash
python manage.py createsuperuser
```
