Project : CRUD Application Development using Bootstrap & Django
Date :10-12-2026
AIM
To develop a Django-based CRUD web application using Bootstrap to perform Create, Read, Update, and Delete operations on student records.

ALGORITHM:
Create a Django project and application.
Define the Student model with required fields such as Name and Email.
Configure the SQLite database and run migrations.
Configure URL routing for Home, Add, Update, and Delete operations.
Create the Home view to retrieve and display student records.
Create the Add view to insert new student records into the database.
Create the Update view to modify existing student records.
Create the Delete view to remove student records from the database.
Design the web pages using Bootstrap with forms, tables, and responsive buttons.
Run the Django server and test all CRUD operations through the web browser.
PROGRAM:
#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""

import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "crudproject.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Is it installed and available on your "
            "PYTHONPATH environment variable? Did you forget to activate a "
            "virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()



OUTPUT:
<img width="690" height="439" alt="Screenshot 2026-12-10 at 11 05 53 AM" src="https://github.com/user-attachments/assets/3e3759fe-4bb8-40f2-a3fb-13308e667f9c" />
<img width="684" height="441" alt="Screenshot 2026-12-10 at 11 15 36 AM" src="https://github.com/user-attachments/assets/e0036f13-b483-41f7-b212-0859c58c8c6e" />



RESULT
A Django-based CRUD web application was successfully developed using Bootstrap to perform Create, Read, Update, and Delete operations on student records with SQLite as the backend database.
