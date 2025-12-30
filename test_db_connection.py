"""
Quick database connection test script
Run this to verify your PostgreSQL credentials before running migrations
"""
import psycopg2
from decouple import config

# Read from .env file
db_name = config('DB_NAME', default='citizen_polling_db')
db_user = config('DB_USER', default='postgres')
db_password = config('DB_PASSWORD', default='postgres')
db_host = config('DB_HOST', default='localhost')
db_port = config('DB_PORT', default='5432')

print("=" * 60)
print("Testing PostgreSQL Database Connection")
print("=" * 60)
print(f"\nAttempting to connect with:")
print(f"  Database: {db_name}")
print(f"  User: {db_user}")
print(f"  Host: {db_host}")
print(f"  Port: {db_port}")
print(f"  Password: {'*' * len(db_password)}")
print()

try:
    # Attempt connection
    conn = psycopg2.connect(
        dbname=db_name,
        user=db_user,
        password=db_password,
        host=db_host,
        port=db_port
    )
    
    print("✅ SUCCESS! Database connection established.")
    print("\nConnection details:")
    print(f"  PostgreSQL version: {conn.server_version}")
    
    # Test query
    cursor = conn.cursor()
    cursor.execute("SELECT version();")
    version = cursor.fetchone()[0]
    print(f"  Server info: {version[:50]}...")
    
    cursor.close()
    conn.close()
    
    print("\n✅ Your database credentials are correct!")
    print("You can now run: python manage.py migrate")
    print("=" * 60)
    
except psycopg2.OperationalError as e:
    print("❌ CONNECTION FAILED!")
    print(f"\nError: {str(e)}")
    print("\n" + "=" * 60)
    print("TROUBLESHOOTING STEPS:")
    print("=" * 60)
    
    if "password authentication failed" in str(e):
        print("\n1. Your password is incorrect.")
        print("   → Edit the .env file and update DB_PASSWORD")
        print("   → Or reset your PostgreSQL password")
        
    elif "database" in str(e).lower() and "does not exist" in str(e).lower():
        print("\n1. The database doesn't exist yet.")
        print("   → Run: createdb -U postgres citizen_polling_db")
        print("   → Or use pgAdmin to create the database")
        
    elif "could not connect" in str(e).lower():
        print("\n1. PostgreSQL server might not be running.")
        print("   → Start PostgreSQL service")
        print("   → Check if PostgreSQL is installed")
        
    print("\n2. Check your .env file:")
    print(f"   Location: s:\\Projects\\Citizen\\.env")
    print("\n3. Common PostgreSQL default passwords:")
    print("   → postgres")
    print("   → admin")
    print("   → root")
    print("   → (empty)")
    
except Exception as e:
    print(f"❌ UNEXPECTED ERROR: {str(e)}")
    
print("\n" + "=" * 60)
