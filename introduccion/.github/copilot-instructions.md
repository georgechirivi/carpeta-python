# Copilot Instructions for AI Coding Agents

## Project Overview
This is a multi-app Django project with the following main components:
- `blog/`, `dashboard/`, `newsletters/`, `portafolio/`, `theme/`: Each is a Django app with its own models, views, forms, admin, migrations, and URLs.
- `core/`: Contains global project settings, URLs, and WSGI/ASGI entry points.
- `static/` and `templates/`: Shared static files and templates, organized by app.
- `db.sqlite3`: Default SQLite database for local development.

## Architecture & Data Flow
- Each app is self-contained, following Django conventions for models, views, forms, and admin.
- Routing is managed via `core/urls.py`, which includes app-specific URL configs.
- Templates are organized by app in `templates/<app>/` and use Django's template inheritance (see `templates/base.html`).
- Static files are served from `static/` and `theme/static/`.

## Developer Workflows
- **Run server:** `python manage.py runserver`
- **Migrations:**
  - Make migrations: `python manage.py makemigrations <app>`
  - Apply migrations: `python manage.py migrate`
- **Testing:**
  - Run all tests: `python manage.py test`
  - App-specific tests: `python manage.py test <app>`
- **Admin:**
  - Access Django admin at `/admin/` (see each app's `admin.py` for model registration)

## Project-Specific Patterns
- Apps are modular; cross-app communication is handled via Django signals or shared models (if present).
- Forms are defined in each app's `forms.py` and used in views for user input.
- Migrations are tracked per app in `migrations/`.
- No custom build scripts; use standard Django management commands.
- Environment is managed via `env/` (Python venv). Activate with `env\Scripts\activate` (Windows).

## Integration Points & Dependencies
- Uses Django (see `requirements.txt` for version).
- SQLite for local DB; can be swapped for other DBs in `core/settings.py`.
- No third-party service integrations detected in codebase.

## Key Files & Directories
- `core/settings.py`: Project settings (DB, installed apps, middleware, etc.)
- `core/urls.py`: Main URL routing
- `<app>/models.py`, `<app>/views.py`, `<app>/forms.py`, `<app>/admin.py`: App logic
- `templates/base.html`: Main template
- `requirements.txt`: Python dependencies
- `manage.py`: Django entry point

## Example Patterns
- To add a new app: `python manage.py startapp <appname>` and register in `core/settings.py`.
- To add a model: Define in `<app>/models.py`, run migrations, register in `<app>/admin.py`.
- To add a view: Define in `<app>/views.py`, add URL in `<app>/urls.py`, create template in `templates/<app>/`.

---
_If any section is unclear or missing important project-specific details, please provide feedback to improve these instructions._
