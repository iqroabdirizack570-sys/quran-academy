QURAN ACADEMY - DJANGO WEBSITE (NO BOOTSTRAP)

Requirements:
- Python installed
- Windows 10/11
- VS Code (optional)

SETUP (Windows PowerShell or VS Code Terminal)
1. Extract this ZIP.
2. Open the extracted quran_academy folder in VS Code.
3. Open Terminal and run:

   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python manage.py makemigrations academy
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver

4. Open http://127.0.0.1:8000/ in Chrome.

PAGES:
- Home: /
- Courses: /courses/
- Register: /register/
- Login: /login/
- Student dashboard: /dashboard/
- Django admin: /admin/

The custom Admin Dashboard is available to staff users at /admin-dashboard/.
Use the superuser account created with createsuperuser to access it.

To add courses:
- Sign in to /admin/ using the superuser account.
- Open Courses and add course records.
- Return to /courses/ to see them.

This starter project uses SQLite and custom HTML/CSS/JavaScript only.
No Bootstrap or other CSS framework is used.
