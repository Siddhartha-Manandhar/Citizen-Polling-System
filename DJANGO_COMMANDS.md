# Django Commands Reference for Citizen Polling System

## Essential Commands

### Development Server
```bash
# Start development server
python manage.py runserver

# Start on different port
python manage.py runserver 8080

# Make server accessible on network
python manage.py runserver 0.0.0.0:8000
```

### Database Operations

```bash
# Create migration files
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Show migrations
python manage.py showmigrations

# Revert last migration
python manage.py migrate polls 0001  # Replace with migration number

# Reset database (careful - deletes all data!)
python manage.py flush
```

### User Management

```bash
# Create superuser
python manage.py createsuperuser

# Change user password
python manage.py changepassword username
```

### Shell and Testing

```bash
# Open Django shell
python manage.py shell

# Run tests
python manage.py test

# Run specific test
python manage.py test polls.tests.UserModelTest

# Run with verbose output
python manage.py test --verbosity=2
```

### Static and Media Files

```bash
# Collect static files for production
python manage.py collectstatic

# Clear collected static files
python manage.py collectstatic --clear --noinput
```

### Database Shell

```bash
# Access database shell
python manage.py dbshell
```

## Useful Django Shell Commands

```python
# Start shell
python manage.py shell

# Import models
from polls.models import User, Poll, PollOption, Vote, Comment, Leader
from django.contrib.auth import get_user_model

# Create a user
User = get_user_model()
user = User.objects.create_user(
    username='testuser',
    password='testpass123',
    name='Test User',
    email='test@example.com',
    province='Ontario',
    city='Toronto'
)

# Create a poll
poll = Poll.objects.create(
    title='Sample Poll',
    description='This is a sample poll',
    is_active=True
)

# Create poll options
option1 = PollOption.objects.create(
    poll=poll,
    option_text='Option 1'
)
option2 = PollOption.objects.create(
    poll=poll,
    option_text='Option 2'
)

# Create a vote
from polls.models import Vote
vote = Vote.objects.create(
    user=user,
    poll=poll,
    option=option1
)

# Query examples
all_polls = Poll.objects.all()
active_polls = Poll.objects.filter(is_active=True)
user_votes = Vote.objects.filter(user=user)
poll_votes = Vote.objects.filter(poll=poll).count()

# Get user by username
user = User.objects.get(username='testuser')

# Get or create
leader, created = Leader.objects.get_or_create(
    name='John Doe',
    defaults={'party': 'Test Party', 'bio': 'Test bio', 'works': 'Test works'}
)

# Update
poll.title = 'Updated Title'
poll.save()

# Delete
poll.delete()

# Bulk create
PollOption.objects.bulk_create([
    PollOption(poll=poll, option_text='Option A'),
    PollOption(poll=poll, option_text='Option B'),
    PollOption(poll=poll, option_text='Option C'),
])
```

## PostgreSQL Commands

```bash
# Connect to PostgreSQL
psql -U postgres

# Connect to database
\c citizen_polling_db

# List tables
\dt

# Describe table
\d polls_poll

# View data
SELECT * FROM "user";
SELECT * FROM polls;
SELECT * FROM vote;

# Count records
SELECT COUNT(*) FROM "user";
SELECT COUNT(*) FROM vote;

# Exit PostgreSQL
\q
```

## Git Commands (Optional)

```bash
# Initialize repository
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Citizen Polling System"

# Create .gitignore (already provided)
# Ensure sensitive files are not tracked

# Check status
git status

# View changes
git diff

# Create branch
git checkout -b feature-name

# Push to remote
git remote add origin <repository-url>
git push -u origin main
```

## Virtual Environment Commands

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Deactivate
deactivate

# Install from requirements
pip install -r requirements.txt

# Update requirements file
pip freeze > requirements.txt

# List installed packages
pip list
```

## Troubleshooting Commands

```bash
# Check Django version
python -m django --version

# Check Python version
python --version

# Verify database connection
python manage.py dbshell

# Check for errors in models
python manage.py check

# Create missing migrations
python manage.py makemigrations

# Show SQL for migrations
python manage.py sqlmigrate polls 0001

# Clear cache (if using caching)
python manage.py clear_cache
```

## Quick Data Operations

### Add Sample Data via Shell

```python
python manage.py shell

# Create Admin User
from polls.models import User
admin = User.objects.create_user(
    username='admin',
    password='admin123',
    name='Admin User',
    email='admin@example.com',
    province='National',
    city='Capital',
    is_admin=True,
    is_staff=True,
    is_superuser=True
)

# Create Leader
from polls.models import Leader
leader = Leader.objects.create(
    name='Sarah Johnson',
    party='Progressive Alliance',
    bio='Experienced politician with focus on environmental issues.',
    works='Led Clean Energy Initiative, Environmental Protection Act'
)

# Create Poll with Options
from polls.models import Poll, PollOption
poll = Poll.objects.create(
    title='Should renewable energy be prioritized?',
    description='Vote on whether the government should prioritize renewable energy development.',
    is_active=True
)

PollOption.objects.bulk_create([
    PollOption(poll=poll, option_text='Yes, absolutely'),
    PollOption(poll=poll, option_text='Yes, but gradually'),
    PollOption(poll=poll, option_text='No preference'),
    PollOption(poll=poll, option_text='No, focus on other issues'),
])

print("Sample data created successfully!")
```

### Clear All Data

```python
python manage.py shell

from polls.models import User, Poll, Vote, Comment, Leader

# Delete all records (careful!)
Vote.objects.all().delete()
Comment.objects.all().delete()
Poll.objects.all().delete()
Leader.objects.all().delete()
# User.objects.all().delete()  # Be careful with this!
```

## Production Deployment Commands

```bash
# Set DEBUG=False in settings.py

# Collect static files
python manage.py collectstatic --noinput

# Run with gunicorn (install first: pip install gunicorn)
gunicorn citizen_polling.wsgi:application --bind 0.0.0.0:8000

# Check deployment readiness
python manage.py check --deploy

# Create database backup
pg_dump -U postgres citizen_polling_db > backup.sql

# Restore database
psql -U postgres citizen_polling_db < backup.sql
```

## Monitoring and Logs

```bash
# View server logs (if running in background)
tail -f logs/django.log

# Check for security issues
python manage.py check --deploy

# Profile database queries (in Django shell)
from django.db import connection
print(connection.queries)
```

## Useful Admin URLs

- Main Admin: http://127.0.0.1:8000/admin/
- Users: http://127.0.0.1:8000/admin/polls/user/
- Polls: http://127.0.0.1:8000/admin/polls/poll/
- Leaders: http://127.0.0.1:8000/admin/polls/leader/
- Votes: http://127.0.0.1:8000/admin/polls/vote/
- Comments: http://127.0.0.1:8000/admin/polls/comment/

## Quick Reference

| Task | Command |
|------|---------|
| Start server | `python manage.py runserver` |
| Create migrations | `python manage.py makemigrations` |
| Apply migrations | `python manage.py migrate` |
| Create superuser | `python manage.py createsuperuser` |
| Run tests | `python manage.py test` |
| Open shell | `python manage.py shell` |
| Collect static | `python manage.py collectstatic` |

---

**Tip**: Always activate your virtual environment before running Django commands!
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```
