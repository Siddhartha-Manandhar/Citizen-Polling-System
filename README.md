# Citizen Polling System

A comprehensive web-based platform designed to promote civic engagement by allowing citizens to participate in opinion polls, discuss public topics, and explore information about political leaders.

## 🌟 Features

### Core Functionality
- **Voting System**: Registered users can vote on polls created and managed exclusively by administrators
- **Topic-Based Discussions**: Each poll includes a comment section for open discussion and opinion sharing
- **Political Leaders Database**: Dedicated section with detailed information about political leaders including party affiliation, biography, and achievements
- **Admin Dashboard**: Comprehensive control panel for managing polls, leaders, votes, and discussions
- **Secure Authentication**: Django-based authentication system distinguishing between admin and regular users
- **Multi-Page Architecture**: Clean separation of concerns with dedicated pages for different functionalities

## 🛠️ Technology Stack

- **Backend**: Python 3.x, Django 4.2+
- **Database**: PostgreSQL
- **Frontend**: HTML5, CSS3
- **Authentication**: Django Authentication System

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- PostgreSQL 12 or higher
- pip (Python package manager)

## 🚀 Installation & Setup

### 1. Clone or Navigate to Project Directory

```bash
cd s:\Projects\Citizen
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure PostgreSQL Database

1. Open PostgreSQL and create a new database:
```sql
CREATE DATABASE citizen_polling_db;
```

2. Update database credentials in `citizen_polling/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'citizen_polling_db',
        'USER': 'your_postgres_username',
        'PASSWORD': 'your_postgres_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

3. **IMPORTANT**: Update the `SECRET_KEY` in `citizen_polling/settings.py` for production:
```python
SECRET_KEY = 'your-secure-secret-key-here'
```

### 6. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account. Make sure to set `is_admin=True` for this user through Django admin after creation.

### 8. Collect Static Files (For Production)

```bash
python manage.py collectstatic
```

### 9. Run Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## 📊 Database Schema

The system uses the following relational tables:

### User Table
- User_ID (Primary Key)
- Username
- Password (Hashed)
- Name
- Province
- City
- Email
- is_admin (Boolean)

### Leader Table
- Leader_ID (Primary Key)
- Name
- Party
- Bio
- Image_url
- Works

### Polls Table
- Poll_ID (Primary Key)
- Title
- Description
- created_at
- is_active

### Poll_options Table
- Option_ID (Primary Key)
- Poll_ID (Foreign Key)
- Option_text

### Vote Table
- Vote_ID (Primary Key)
- User_ID (Foreign Key)
- Poll_ID (Foreign Key)
- Option_ID (Foreign Key)
- voted_at

### Comment Table
- Comment_ID (Primary Key)
- User_ID (Foreign Key)
- Poll_ID (Foreign Key)
- Comment_text
- created_at

## 🎯 Usage Guide

### For Regular Users

1. **Registration**: Navigate to `/register/` to create an account
2. **Login**: Access the system at `/login/`
3. **View Polls**: Browse active polls on the home page
4. **Vote**: Click on a poll and select your preferred option
5. **Discuss**: Add comments to any poll to share your thoughts
6. **Explore Leaders**: View political leader profiles in the Leaders section

### For Administrators

1. **Access Admin Dashboard**: Navigate to `/admin-dashboard/` after logging in as admin
2. **Django Admin Panel**: Use `/admin/` for full administrative control
3. **Create Polls**: 
   - Go to Django admin panel
   - Navigate to Polls → Add Poll
   - Add poll options using inline forms
4. **Manage Leaders**: Add, edit, or remove political leader information
5. **Monitor Activity**: View statistics and recent activity on the dashboard

## 🔐 Security Features

- Password hashing using Django's built-in authentication
- CSRF protection on all forms
- Login required decorators for protected views
- Admin-only access control for sensitive operations
- SQL injection prevention through ORM
- One vote per user per poll constraint

## 📁 Project Structure

```
Citizen/
│
├── citizen_polling/          # Main project directory
│   ├── __init__.py
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
│
├── polls/                   # Main application
│   ├── migrations/          # Database migrations
│   ├── __init__.py
│   ├── admin.py            # Admin configuration
│   ├── apps.py             # App configuration
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── urls.py             # URL routing
│   └── forms.py            # Form definitions
│
├── templates/              # HTML templates
│   ├── base.html
│   └── polls/
│       ├── login.html
│       ├── register.html
│       ├── polls_list.html
│       ├── poll_detail.html
│       ├── leaders_list.html
│       ├── leader_detail.html
│       └── admin_dashboard.html
│
├── static/                 # Static files
│   └── css/
│       └── style.css
│
├── media/                  # User uploaded files
│   └── leaders/           # Leader images
│
├── manage.py              # Django management script
└── requirements.txt       # Python dependencies
```

## 🔧 Configuration

### Environment Variables (Production)

For production deployment, use environment variables:

```python
import os
from decouple import config

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', cast=lambda v: [s.strip() for s in v.split(',')])
```

### Static and Media Files

- **Development**: Files are served automatically by Django
- **Production**: Configure a proper web server (nginx/Apache) to serve static files

## 🐛 Troubleshooting

### Database Connection Issues
- Verify PostgreSQL is running
- Check database credentials in settings.py
- Ensure the database exists

### Migration Errors
```bash
python manage.py makemigrations --empty polls
python manage.py migrate --fake
```

### Static Files Not Loading
```bash
python manage.py collectstatic --clear
```

### Permission Denied for Admin Features
- Ensure user's `is_admin` flag is set to True
- Check in Django admin panel: Users → Select user → Set is_admin checkbox

## 📈 Future Enhancements

Potential features for future development:
- Real-time poll results with WebSockets
- Email notifications for new polls
- Advanced analytics and reporting
- Poll scheduling (start/end dates)
- Multi-language support
- Social media integration
- API for mobile applications
- Export poll results to PDF/CSV

## 🤝 Contributing

This is an educational project. Contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📝 License

This project is created for educational purposes.

## 👥 Support

For issues, questions, or contributions, please refer to the project documentation or contact the development team.

## 🎓 Credits

Developed as part of the Citizen Polling System project to promote civic engagement and transparent political discourse.

---

**Version**: 1.0.0  
**Last Updated**: December 30, 2025  
**Status**: Active Development
