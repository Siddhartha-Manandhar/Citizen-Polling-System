@echo off
echo ========================================
echo Citizen Polling System - Setup Script
echo ========================================
echo.

echo [1/7] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo Error: Failed to create virtual environment
    pause
    exit /b 1
)
echo Virtual environment created successfully!
echo.

echo [2/7] Activating virtual environment...
call venv\Scripts\activate.bat
echo.

echo [3/7] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo [4/7] Creating .env file from template...
if not exist .env (
    copy .env.example .env
    echo .env file created! Please edit it with your database credentials.
    echo.
    echo IMPORTANT: Before continuing, please:
    echo 1. Create PostgreSQL database 'citizen_polling_db'
    echo 2. Edit .env file with your database credentials
    echo.
    pause
) else (
    echo .env file already exists.
    echo.
)

echo [5/7] Running database migrations...
python manage.py makemigrations
python manage.py migrate
if errorlevel 1 (
    echo Error: Database migration failed. Check your database configuration.
    pause
    exit /b 1
)
echo Database migrations completed successfully!
echo.

echo [6/7] Creating media directories...
if not exist media\leaders mkdir media\leaders
echo Media directories created!
echo.

echo [7/7] Setup complete!
echo.
echo ========================================
echo Next Steps:
echo ========================================
echo 1. Create a superuser: python manage.py createsuperuser
echo 2. Start the server: python manage.py runserver
echo 3. Access the application at http://127.0.0.1:8000/
echo 4. Access Django admin at http://127.0.0.1:8000/admin/
echo ========================================
echo.
pause
