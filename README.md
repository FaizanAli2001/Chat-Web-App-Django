# Faizan Chat

A Django chat web application with user accounts and private user-to-user messaging.

## Features

- User registration, login, and logout
- Browse available users
- Open a private chat with another user
- Send messages without refreshing the page
- Poll for new messages every second
- Display sent and received messages with timestamps

## Project Structure

```text
faizan_chat/
├── manage.py
├── apps/
│   ├── accounts/
│   └── chat/
├── faizan_chat/
└── templates/
```

## Requirements

- Python 3.14 or compatible Python 3 version
- Django

## Setup

From the repository root, activate the existing virtual environment:

```powershell
.\.env\Scripts\Activate.ps1
```

Enter the Django project directory:

```powershell
cd faizan_chat
```

If dependencies are not installed yet, install Django:

```powershell
python -m pip install django
```

Apply database migrations:

```powershell
python manage.py migrate
```

Create an administrator account if needed:

```powershell
python manage.py createsuperuser
```

## Run the Development Server

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000/ in a browser.

## Chat Routes

- `/` - Accounts and available users
- `/accounts/register/` - Register a new account
- `/accounts/login/` - Log in
- `/chat/<username>/` - Open a chat
- `/chat/<username>/get-messages/` - Retrieve chat messages as JSON
- `/admin/` - Django administration

A user must be logged in to access chat pages.

## Checks and Tests

Run Django system checks:

```powershell
python manage.py check
```

Run the test suite:

```powershell
python manage.py test
```

## Database

The project uses SQLite during development. The database file is `faizan_chat/db.sqlite3`.

## Production Notes

Before deploying, set `DEBUG = False`, configure `ALLOWED_HOSTS`, use a secure `SECRET_KEY`, and review Django's deployment checklist.
