# Deployment Guide - Citizen Polling System

## Pre-Deployment Checklist

- [ ] All features tested locally
- [ ] Database backup created
- [ ] SECRET_KEY changed for production
- [ ] DEBUG set to False
- [ ] ALLOWED_HOSTS configured
- [ ] Static files collected
- [ ] Media files directory configured
- [ ] PostgreSQL production database ready
- [ ] SSL certificate obtained (for HTTPS)

## Production Settings Configuration

### 1. Environment Variables

Create a `.env` file with production values:

```env
# Production Settings
SECRET_KEY=your-super-secret-production-key-change-this
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database
DB_NAME=citizen_polling_db
DB_USER=production_user
DB_PASSWORD=strong_production_password
DB_HOST=your-db-host
DB_PORT=5432

# Email (optional)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### 2. Update settings.py for Production

Add to `citizen_polling/settings.py`:

```python
import os
from pathlib import Path

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.getenv('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', 'localhost').split(',')

# Security Settings
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# Static files for production
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
```

## Deployment Options

### Option 1: Deploy on Heroku

#### Step 1: Prepare for Heroku

```bash
# Install additional packages
pip install gunicorn whitenoise dj-database-url psycopg2-binary
pip freeze > requirements.txt
```

#### Step 2: Create Procfile

Create `Procfile` (no extension):
```
web: gunicorn citizen_polling.wsgi --log-file -
```

#### Step 3: Create runtime.txt

Create `runtime.txt`:
```
python-3.11.0
```

#### Step 4: Update settings.py

Add at the top of settings.py:
```python
import dj_database_url

# Heroku database
DATABASES = {
    'default': dj_database_url.config(
        default=os.getenv('DATABASE_URL')
    )
}

# Whitenoise for static files
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Add this
    # ... rest of middleware
]

STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

#### Step 5: Deploy to Heroku

```bash
# Login to Heroku
heroku login

# Create Heroku app
heroku create citizen-polling-system

# Set environment variables
heroku config:set SECRET_KEY='your-secret-key'
heroku config:set DEBUG=False

# Add PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Push code
git push heroku main

# Run migrations
heroku run python manage.py migrate

# Create superuser
heroku run python manage.py createsuperuser

# Open app
heroku open
```

### Option 2: Deploy on DigitalOcean/VPS

#### Step 1: Server Setup

```bash
# Update system
sudo apt update
sudo apt upgrade -y

# Install Python and PostgreSQL
sudo apt install python3-pip python3-venv postgresql postgresql-contrib nginx -y

# Create project directory
sudo mkdir -p /var/www/citizen_polling
cd /var/www/citizen_polling
```

#### Step 2: Setup Application

```bash
# Clone/Upload your project
git clone <your-repo> .

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn
```

#### Step 3: Configure PostgreSQL

```bash
# Switch to postgres user
sudo -u postgres psql

# Create database and user
CREATE DATABASE citizen_polling_db;
CREATE USER citizen_user WITH PASSWORD 'strong_password';
ALTER ROLE citizen_user SET client_encoding TO 'utf8';
ALTER ROLE citizen_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE citizen_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE citizen_polling_db TO citizen_user;
\q
```

#### Step 4: Configure Gunicorn

Create `/etc/systemd/system/citizen_polling.service`:

```ini
[Unit]
Description=Citizen Polling Gunicorn daemon
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/citizen_polling
Environment="PATH=/var/www/citizen_polling/venv/bin"
ExecStart=/var/www/citizen_polling/venv/bin/gunicorn \
    --workers 3 \
    --bind unix:/var/www/citizen_polling/citizen_polling.sock \
    citizen_polling.wsgi:application

[Install]
WantedBy=multi-user.target
```

Start Gunicorn:
```bash
sudo systemctl start citizen_polling
sudo systemctl enable citizen_polling
```

#### Step 5: Configure Nginx

Create `/etc/nginx/sites-available/citizen_polling`:

```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        root /var/www/citizen_polling;
    }
    
    location /media/ {
        root /var/www/citizen_polling;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/var/www/citizen_polling/citizen_polling.sock;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/citizen_polling /etc/nginx/sites-enabled
sudo nginx -t
sudo systemctl restart nginx
```

#### Step 6: Setup SSL (Let's Encrypt)

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

### Option 3: Deploy on PythonAnywhere

#### Step 1: Create Account
- Sign up at pythonanywhere.com
- Choose appropriate plan

#### Step 2: Upload Code
- Use Git or manual upload
- Upload to `/home/yourusername/citizen_polling`

#### Step 3: Create Virtual Environment
```bash
mkvirtualenv --python=/usr/bin/python3.10 citizen_env
pip install -r requirements.txt
```

#### Step 4: Configure Web App
- Go to Web tab
- Add new web app
- Choose Manual configuration
- Select Python version
- Set source code: `/home/yourusername/citizen_polling`
- Set virtualenv: `/home/yourusername/.virtualenvs/citizen_env`

#### Step 5: Configure WSGI File
Edit WSGI file:
```python
import os
import sys

path = '/home/yourusername/citizen_polling'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'citizen_polling.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

#### Step 6: Static Files
- Set Static URL: `/static/`
- Set Static directory: `/home/yourusername/citizen_polling/staticfiles/`
- Run: `python manage.py collectstatic`

## Post-Deployment Tasks

### 1. Run Migrations
```bash
python manage.py migrate
```

### 2. Create Superuser
```bash
python manage.py createsuperuser
```

### 3. Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### 4. Test Application
- Test all pages
- Test voting functionality
- Test comment system
- Test admin dashboard
- Test file uploads

### 5. Setup Monitoring

#### Basic Monitoring Script
Create `monitor.sh`:
```bash
#!/bin/bash
if ! curl -f http://yourdomain.com > /dev/null 2>&1; then
    echo "Site is down!" | mail -s "Alert: Site Down" admin@yourdomain.com
fi
```

Add to crontab:
```bash
*/5 * * * * /path/to/monitor.sh
```

### 6. Database Backups

Create backup script `backup.sh`:
```bash
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump -U citizen_user citizen_polling_db > /backups/db_$DATE.sql
find /backups -name "db_*.sql" -mtime +7 -delete
```

Schedule daily:
```bash
0 2 * * * /path/to/backup.sh
```

## Performance Optimization

### 1. Database Indexing
Add to models.py:
```python
class Meta:
    indexes = [
        models.Index(fields=['created_at']),
        models.Index(fields=['is_active']),
    ]
```

### 2. Caching
Install Redis:
```bash
pip install django-redis
```

Add to settings.py:
```python
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

### 3. Enable Compression
```python
# settings.py
MIDDLEWARE = [
    'django.middleware.gzip.GZipMiddleware',
    # ... rest
]
```

## Security Best Practices

1. **Use strong SECRET_KEY**
   ```bash
   python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
   ```

2. **Enable HTTPS only**
3. **Regular security updates**
4. **Database user with limited privileges**
5. **Regular backups**
6. **Monitor access logs**
7. **Rate limiting on login**
8. **Strong password policies**

## Troubleshooting Deployment

### Static Files Not Loading
```bash
python manage.py collectstatic --clear
# Check STATIC_ROOT and STATIC_URL
```

### Database Connection Error
- Verify credentials in .env
- Check PostgreSQL is running
- Verify firewall rules

### 500 Error
```bash
# Check logs
tail -f /var/log/nginx/error.log
journalctl -u citizen_polling -f
```

### Permission Errors
```bash
sudo chown -R www-data:www-data /var/www/citizen_polling
sudo chmod -R 755 /var/www/citizen_polling
```

## Maintenance

### Regular Tasks
- Weekly database backups
- Monthly dependency updates
- Security patches
- Log rotation
- Performance monitoring

### Update Application
```bash
# Pull latest code
git pull origin main

# Update dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Collect static
python manage.py collectstatic --noinput

# Restart services
sudo systemctl restart citizen_polling
sudo systemctl restart nginx
```

## Support and Monitoring

### Setup Email Alerts

Add to settings.py:
```python
ADMINS = [('Admin Name', 'admin@yourdomain.com')]
MANAGERS = ADMINS

# Email on 500 errors
LOGGING = {
    'version': 1,
    'handlers': {
        'mail_admins': {
            'level': 'ERROR',
            'class': 'django.utils.log.AdminEmailHandler',
        }
    },
    'loggers': {
        'django': {
            'handlers': ['mail_admins'],
            'level': 'ERROR',
        },
    },
}
```

---

**Remember**: Always test deployment on staging environment before production!
