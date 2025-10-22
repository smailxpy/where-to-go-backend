# Where-to-Go Backend (Django) - Test Task

This repository is a ready-to-run Django backend for the "Where to go" project.
It implements:
- `places` Django app with `Place` and `PlaceImage` models
- Django admin with image inline and rich text field (django-ckeditor recommended)
- DRF endpoints:
  - `GET /api/places/geojson/` → GeoJSON FeatureCollection of places
  - `GET /api/places/<place_id>/` → Place detail JSON matching frontend spec
- Example fixture with two sample places

## Quick start (local, without Docker)

1. Create virtualenv and activate:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run migrations and create superuser:
```bash
python manage.py migrate
python manage.py createsuperuser
```

3. Load sample data (optional):
```bash
python manage.py loaddata sample_places.json
```

4. Run server:
```bash
python manage.py runserver
```

Access admin at http://127.0.0.1:8000/admin/ and API at http://127.0.0.1:8000/api/places/geojson/

## Docker
A simple `docker-compose.yml` is included for convenience.

## Notes
- Media files are stored in `media/`.
- For rich text editing in admin, install `django-ckeditor` and add `ckeditor` to `INSTALLED_APPS`.
- This skeleton is meant to be extended (tests, CI, storage, production settings).

