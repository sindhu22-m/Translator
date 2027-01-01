# Translator

A **Django** web application that translates text into **Hindi**, **Kannada**, and **Tamil** using `deep-translator` (Google Translate), with user authentication and per-user translation history stored in SQLite.

## Features

- **User authentication:** Sign up, log in, and log out using Django's built-in auth system (`UserCreationForm`, `authenticate`, `login`, `LogoutView`).
- **Text translation:** Auto-detects the source language and translates input text into:
  - Hindi (`hi`)
  - Kannada (`kn`)
  - Tamil (`ta`)
- **Translation history:** Saves each translation to the database (`Translation` model) and displays the user's 10 most recent translations.
- **Language-themed UI:** Dynamic styling and static background imagery for the translator interface.

## Project Structure

```text
Translator/
├── manage.py
├── translator/                  # Django project configuration
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── main/                        # Core translator app
    ├── models.py                # Translation model (user, original_text, translated_text, language, date_created)
    ├── views.py                 # Home (translation + history), login, logout, signup views
    ├── urls.py                  # App routes ('', 'signup/', 'login/', 'logout/')
    ├── migrations/              # Database migrations
    ├── static/main/             # Static images
    └── templates/main/          # index.html, login.html, signup.html
```

## Setup

### 1. Create a virtual environment and install dependencies

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

pip install django deep-translator
```

### 2. Apply migrations

```bash
python manage.py migrate
```

### 3. Run the development server

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser, create an account on `/signup/`, and start translating.

## Note on Configuration

`translator/settings.py` currently uses Django's default development settings (`DEBUG = True`, SQLite, and a local development `SECRET_KEY`). Before deploying to production, set `DEBUG = False`, configure `ALLOWED_HOSTS`, and load `SECRET_KEY` from an environment variable.
