Minimal Django + MongoDB e-commerce trial project.

Setup (Windows PowerShell):

1. create virtualenv and activate

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. copy `.env.example` to `.env` and edit

3. run migrations and create superuser

```powershell
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

4. optional: load sample products

```powershell
python manage.py seed_products
```

Notes: domain data lives in MongoDB via mongoengine. Django still uses SQLite for sessions/auth so run the migrations above once. Products and orders can be added either through the site (seed command creates examples) or via Mongo tools.
