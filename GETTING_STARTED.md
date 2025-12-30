# 🚀 Getting Started - Citizen Polling System

## Welcome! 👋

This guide will help you get the Citizen Polling System running in just a few minutes.

---

## 📋 What You Need

Before starting, make sure you have:

```
✅ Python 3.8 or higher
✅ PostgreSQL 12 or higher
✅ Text editor (VS Code, PyCharm, etc.)
✅ Terminal/Command Prompt
✅ 15 minutes of time
```

---

## 🎯 Quick Start (5 Minutes)

### Step 1: Open Terminal

Navigate to the project directory:

```bash
cd s:\Projects\Citizen
```

### Step 2: Run Setup Script

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

The script will:
- ✅ Create virtual environment
- ✅ Install dependencies
- ✅ Create .env file
- ✅ Prompt for database setup

### Step 3: Configure Database

1. **Create PostgreSQL database:**
   ```sql
   CREATE DATABASE citizen_polling_db;
   ```

2. **Edit `.env` file:**
   ```env
   DB_NAME=citizen_polling_db
   DB_USER=postgres
   DB_PASSWORD=your_password
   ```

### Step 4: Complete Setup

```bash
# Activate virtual environment (if not already active)
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Run migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser
```

### Step 5: Start Server

```bash
python manage.py runserver
```

### Step 6: Access Application

Open your browser:
- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

---

## 📖 Detailed Setup (15 Minutes)

If the quick start didn't work, follow these detailed steps:

### 1️⃣ Create Virtual Environment

```bash
# Create venv
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# You should see (venv) in your terminal
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

Expected output:
```
Successfully installed Django-4.2.0 psycopg2-binary-2.9.0 Pillow-10.0.0 ...
```

### 3️⃣ Setup PostgreSQL

**Option A: Using psql (Command Line)**
```bash
psql -U postgres
```

Then run:
```sql
CREATE DATABASE citizen_polling_db;
\q
```

**Option B: Using pgAdmin**
1. Open pgAdmin
2. Right-click "Databases"
3. Create → Database
4. Name: `citizen_polling_db`
5. Save

### 4️⃣ Configure Environment

Create `.env` file (or copy from `.env.example`):

```env
SECRET_KEY=your-secret-key-here
DEBUG=True

DB_NAME=citizen_polling_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

ALLOWED_HOSTS=localhost,127.0.0.1
```

Or update `citizen_polling/settings.py` directly:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'citizen_polling_db',
        'USER': 'postgres',  # Your username
        'PASSWORD': 'your_password',  # Your password
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 5️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

Expected output:
```
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying polls.0001_initial... OK
  ...
```

### 6️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

Fill in:
```
Username: admin
Email: admin@example.com
Password: ******
Password (again): ******
```

### 7️⃣ Start Development Server

```bash
python manage.py runserver
```

Expected output:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

---

## 🎨 First Steps After Setup

### 1. Access Django Admin

1. Go to: http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. Navigate to Users → Click your user
4. ✅ Check "is_admin" checkbox
5. Save

### 2. Create Your First Poll

**Via Django Admin:**

1. Go to "Polls" → "Add Poll"
2. Fill in:
   ```
   Title: Should we invest in renewable energy?
   Description: Vote on whether government should prioritize renewable energy.
   ✅ Is active
   ```
3. Add Poll Options (inline forms):
   ```
   Option 1: Yes, absolutely
   Option 2: Yes, but gradually
   Option 3: No preference
   Option 4: No
   ```
4. Save

### 3. Add a Political Leader

1. Go to "Political Leaders" → "Add Political Leader"
2. Fill in:
   ```
   Name: Sarah Johnson
   Party: Progressive Alliance
   Bio: Experienced leader focusing on environmental issues...
   Works: Led Clean Energy Initiative, Environmental Protection Act...
   ```
3. Optionally upload image
4. Save

### 4. Create a Test User

1. Logout from admin
2. Go to: http://127.0.0.1:8000/register/
3. Fill registration form
4. Login with new account

### 5. Test Voting

1. Go to Polls page
2. Click on your poll
3. Select an option
4. Submit vote
5. View results!

### 6. Test Comments

1. On poll detail page
2. Scroll to discussion section
3. Add a comment
4. Submit
5. See it appear!

---

## 🔍 Troubleshooting

### Problem: "psycopg2" installation failed

**Solution:**
```bash
pip install psycopg2-binary
```

### Problem: "No module named 'django'"

**Solution:**
Activate virtual environment:
```bash
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

### Problem: Database connection error

**Solution:**
1. Ensure PostgreSQL is running
2. Check credentials in `.env` or `settings.py`
3. Verify database exists:
   ```bash
   psql -U postgres -l
   ```

### Problem: "Table doesn't exist" error

**Solution:**
Run migrations:
```bash
python manage.py migrate
```

### Problem: Static files not loading

**Solution:**
```bash
python manage.py collectstatic
```

### Problem: Can't access admin dashboard

**Solution:**
Ensure your user has `is_admin=True`:
1. Login to Django admin
2. Go to Users
3. Edit your user
4. Check "is_admin"
5. Save

---

## 📚 Next Steps

After basic setup:

### Learn the System

1. **Read Documentation**
   - [README.md](README.md) - Complete documentation
   - [VISUAL_GUIDE.md](VISUAL_GUIDE.md) - Architecture diagrams
   - [INDEX.md](INDEX.md) - Documentation index

2. **Add Sample Data**
   - Follow [SAMPLE_DATA.md](SAMPLE_DATA.md)
   - Create 3-4 polls
   - Add 2-3 leaders
   - Create test users

3. **Explore Features**
   - Test voting as regular user
   - Try admin dashboard
   - Add comments
   - View leader profiles

### Customize

1. **Change Styling**
   - Edit `static/css/style.css`
   - Update colors, fonts, layout

2. **Add Features**
   - Extend models in `polls/models.py`
   - Add views in `polls/views.py`
   - Create templates

3. **Configure**
   - Update settings in `settings.py`
   - Add email configuration
   - Set up caching

### Deploy

When ready for production:
- Read [DEPLOYMENT.md](DEPLOYMENT.md)
- Choose platform (Heroku, VPS, etc.)
- Follow deployment guide

---

## 🎓 Learning Resources

### Django Concepts Used

```
✅ Models & ORM
✅ Views & URL Routing
✅ Templates & Template Tags
✅ Forms & Form Validation
✅ Authentication & Authorization
✅ Admin Customization
✅ Static & Media Files
✅ Database Migrations
```

### Files to Explore

1. **Models**: `polls/models.py`
   - See database structure
   - Understand relationships

2. **Views**: `polls/views.py`
   - See business logic
   - Understand flow

3. **Templates**: `templates/polls/`
   - See HTML structure
   - Understand UI

4. **Admin**: `polls/admin.py`
   - See admin customization

---

## 📊 Quick Command Reference

```bash
# Start server
python manage.py runserver

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Open Django shell
python manage.py shell

# Run tests
python manage.py test

# Collect static files
python manage.py collectstatic
```

---

## 🎯 Success Checklist

You're successfully set up when:

- ✅ Server starts without errors
- ✅ You can access http://127.0.0.1:8000/
- ✅ Login/registration works
- ✅ You can create polls (as admin)
- ✅ You can vote on polls
- ✅ You can add comments
- ✅ Admin dashboard accessible
- ✅ Leader profiles visible

---

## 💡 Tips

### Development Tips

1. **Keep terminal open** with server running
2. **Use another terminal** for commands
3. **Check browser console** for errors
4. **Read error messages** carefully
5. **Use Django shell** for testing

### Best Practices

1. **Always activate venv** before working
2. **Run migrations** after model changes
3. **Use Git** for version control
4. **Back up database** regularly
5. **Test features** after changes

---

## 🆘 Getting Help

### If You're Stuck:

1. **Check Documentation**
   - README.md for comprehensive info
   - DJANGO_COMMANDS.md for commands
   - TROUBLESHOOTING section

2. **Check Files**
   - Review error messages
   - Check settings.py
   - Verify database connection

3. **Common Issues**
   - Virtual environment not activated
   - Database not running
   - Wrong Python version
   - Missing dependencies

### Resources:

- 📖 [Django Documentation](https://docs.djangoproject.com/)
- 📖 [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- 📧 Project Documentation: INDEX.md

---

## 🎉 You're Ready!

Congratulations! You now have:

✅ Working Citizen Polling System  
✅ Local development environment  
✅ Admin access  
✅ Understanding of basic operations  
✅ Resources to learn more  

**Start exploring and building your civic engagement platform! 🚀**

---

## 📍 Quick Links

- **Main App**: http://127.0.0.1:8000/
- **Login**: http://127.0.0.1:8000/login/
- **Register**: http://127.0.0.1:8000/register/
- **Admin**: http://127.0.0.1:8000/admin/
- **Dashboard**: http://127.0.0.1:8000/admin-dashboard/

---

**Questions?** Check [INDEX.md](INDEX.md) for full documentation navigation!
