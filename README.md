# Luminous Ideal School

Root-level Django modular monolith. See docs/master/ARCHITECTURE_V1.1_ROOT_LAYOUT.md and the approved roadmap.

Foundation validation branch: Python 3.13, Django 5.2 LTS, PostgreSQL 16 proposed baseline, psycopg 3. Install requirements in a virtual environment and export values from .env.example manually (do not commit real secrets). Generate a random key with Python secrets.token_urlsafe(64).

Run python manage.py check and python manage.py test tests. For local development only, set DJANGO_DEBUG=1 and run python manage.py runserver. /health/ is process liveness only. Initial identity and school migrations are candidate-only; run only against isolated development/CI PostgreSQL. Authentication remains disabled until approved security services are implemented. No public or dashboard UI routes are exposed yet. Original static design references are unchanged. Not production ready.
