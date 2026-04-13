# API Server

Your Django API server goes here. Follow the steps below to get started.

## Setup

1. **Create and activate a virtual environment:**

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

2. **Install requirements:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Start a new Django project:**

   ```bash
   django-admin startproject your_project_name .
   ```

   (The `.` at the end keeps things tidy by putting files in the current directory.)

4. **Create your app:**

   ```bash
   python manage.py startapp your_app_name
   ```

5. **Register your app** by adding `"your_app_name"` to the `INSTALLED_APPS` list in `your_project_name/settings.py`.

6. **Verify everything works:**

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

   Visit http://127.0.0.1:8000/ -- you should see the Django welcome page. You're ready to start building!
