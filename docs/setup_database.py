"""
docs/setup_database.py
Run this script ONCE to create the MySQL database and user.

Usage:
    python docs/setup_database.py

You will be prompted for the MySQL root password.
"""
import getpass
import sys

try:
    import pymysql
except ImportError:
    print("ERROR: PyMySQL not installed. Run: pip install PyMySQL")
    sys.exit(1)

print("=" * 60)
print("  E-Learning Platform — MySQL Database Setup")
print("=" * 60)
print()

host = input("MySQL host [127.0.0.1]: ").strip() or "127.0.0.1"
port = int(input("MySQL port [3306]: ").strip() or "3306")
root_user = input("MySQL admin username [root]: ").strip() or "root"
root_password = getpass.getpass(f"Password for '{root_user}': ")

DB_NAME = "elearning_db"
APP_USER = "elearning_user"
APP_PASS = "ELearn@2024#Secure"

sql_statements = [
    f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;",
    f"CREATE USER IF NOT EXISTS '{APP_USER}'@'localhost' IDENTIFIED BY '{APP_PASS}';",
    f"GRANT ALL PRIVILEGES ON `{DB_NAME}`.* TO '{APP_USER}'@'localhost';",
    "FLUSH PRIVILEGES;",
]

try:
    conn = pymysql.connect(
        host=host,
        port=port,
        user=root_user,
        password=root_password,
    )
    cursor = conn.cursor()
    for stmt in sql_statements:
        print(f"  Executing: {stmt[:70]}...")
        cursor.execute(stmt)
    conn.commit()
    cursor.close()
    conn.close()
    print()
    print("✅ Database setup complete!")
    print(f"   Database : {DB_NAME}")
    print(f"   User     : {APP_USER}")
    print(f"   Password : {APP_PASS}")
    print()
    print("Your .env file is already configured with these credentials.")
    print("Next step: run 'python manage.py migrate'")

except pymysql.err.OperationalError as e:
    print(f"\n❌ Connection failed: {e}")
    print("   Check your MySQL host, port, username, and password.")
    sys.exit(1)

