# Citizen Polling System - Quick Start Guide

## Installation Steps

### 1. Set Up Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Database
Create PostgreSQL database:
```sql
CREATE DATABASE citizen_polling_db;
```

Update `citizen_polling/settings.py` with your PostgreSQL credentials.

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Admin User
```bash
python manage.py createsuperuser
```

### 6. Start Server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

## First Steps

1. Login with superuser credentials
2. Go to `/admin/` to access Django admin panel
3. Mark your user as admin (is_admin checkbox)
4. Create your first poll with options
5. Add political leaders
6. Register regular users to test voting

## Default URLs

- Home/Polls List: `/`
- Login: `/login/`
- Register: `/register/`
- Leaders: `/leaders/`
- Admin Dashboard: `/admin-dashboard/`
- Django Admin: `/admin/`

## Important Notes

- Change SECRET_KEY in settings.py for production
- Ensure PostgreSQL is running before starting Django
- Admin users need `is_admin=True` flag for dashboard access
- Each user can vote once per poll
