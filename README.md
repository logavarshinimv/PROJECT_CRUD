# Student CRUD Application

A beginner-friendly Django application for creating, viewing, editing, and deleting student records. It uses Bootstrap 5 for the interface and SQLite for the database.

## Requirements

- macOS with Python 3 installed
- Visual Studio Code (optional, but recommended)
- Internet access when installing Django and loading the Bootstrap CDN

## 1. Check Python and pip

In Terminal, check that Python and pip are available:

```bash
python3 --version
python3 -m pip --version
```

This project was set up with Python 3.14.8 and pip 26.2.1.

## 2. Open the project

Open Terminal and move into the project folder:

```bash
cd PROJECT_CRUD
```

To open this folder in VS Code, run:

```bash
code .
```

If Terminal says `code: command not found`, open VS Code, choose **File → Open Folder...**, and select the `PROJECT_CRUD` folder.

## 3. Create and activate a virtual environment

Run these commands from the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

The virtual environment keeps this project's Python packages separate. After activation, your Terminal prompt normally starts with `(.venv)`.

## 4. Install Django

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

`requirements.txt` records the Django dependency so it can be installed again on another computer.

## 5. Create the database tables

```bash
python manage.py makemigrations students
python manage.py migrate
```

`makemigrations` creates a migration describing the `Student` model. `migrate` applies migrations and creates the SQLite database file (`db.sqlite3`) and its tables.

## 6. Check and test the project

```bash
python manage.py check
python manage.py test
```

The tests exercise listing, creating, updating, and deleting student records.

## 7. Start the development server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser. To stop the server, return to Terminal and press **Control-C**.

## 8. Try the CRUD operations

1. **Create:** Select **Add Student**, enter a name and a valid email address, then select **Save Student**.
2. **Read:** The home page displays saved students in the records table.
3. **Update:** Select **Edit**, change the student's details, then select **Save Changes**.
4. **Delete:** Select **Delete** and confirm the browser prompt. Deletion uses a POST form with Django's CSRF protection.

The records are stored in the local `db.sqlite3` file and remain available after restarting the server.

## Project structure

```text
PROJECT_CRUD/
├── manage.py
├── requirements.txt
├── db.sqlite3                 # Created by migrate; ignored by Git
├── crudproject/
│   ├── __init__.py            # Marks this folder as a Python package
│   ├── settings.py            # Installed apps, templates, and SQLite settings
│   ├── urls.py                # Project routes, including the students app
│   ├── asgi.py                # ASGI server entry point
│   └── wsgi.py                # WSGI server entry point
└── students/
    ├── __init__.py            # Marks this folder as a Python package
    ├── admin.py               # Student registration in Django admin
    ├── apps.py                # Application configuration
    ├── forms.py               # Validated name and email form
    ├── models.py              # Student database model
    ├── tests.py               # CRUD behavior tests
    ├── urls.py                # Home, add, update, and delete routes
    ├── views.py               # CRUD request handling
    ├── migrations/            # Database change history, including 0001_initial.py
    └── templates/students/
        ├── base.html          # Shared Bootstrap layout
        ├── home.html          # Student table and actions
        ├── add.html           # New student form
        └── update.html        # Edit student form
```

## Common commands

Activate the environment again in a new Terminal window:

```bash
cd PROJECT_CRUD
source .venv/bin/activate
```

If you change `students/models.py`, create and apply a migration:

```bash
python manage.py makemigrations students
python manage.py migrate
```

If you see an error, copy the complete Terminal traceback and inspect it before changing files; the final lines usually identify the cause.
