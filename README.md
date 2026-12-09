# [Weather Awareness]

## Collects Weather Data from the NWS API, stores selected amounts of information into a database, allows for a client to retrieve and filter through questions.

[Describe what your application does in 2-3 sentences. What problem does it solve? Who is it for?]

## Uses the National Weather Service API system

[National Weather Service API](https://api.weather.gov/)

[Brief description of what data you pull from this API and why.]

## Setup

### API Server

```bash
cd api
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt

django-admin startproject [your_project_name] .
python manage.py startapp [your_app_name]

# Add your app to INSTALLED_APPS in settings.py, then:
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

### Client

```bash
cd client
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt

python main.py
```

## Data Model

[Describe your Django models here. What data are you storing? How do the models relate to each other?]

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | /api/[resource]/ | [What it returns] |
| POST   | /api/[resource]/ | [What it creates] |
| GET    | /api/[resource]/:id/ | [What it returns] |
| PUT    | /api/[resource]/:id/ | [What it updates] |
| DELETE | /api/[resource]/:id/ | [What it deletes] |

[Add or remove rows as needed for your project.]

## Running Tests

### API Tests

```bash
cd api
source venv/bin/activate
pytest
```

### Client Tests

```bash
cd client
source venv/bin/activate
pytest
```

---

**Note:** Replace all `[bracketed placeholders]` above with your own content. Delete this note when you're done!
