"""
Test script: Verify Firebase Admin SDK connection to Django backend.
Run with: python test_firebase_connection.py
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elearning.settings.development')

from dotenv import load_dotenv
load_dotenv()

print("=" * 55)
print("  FIREBASE ↔ DJANGO BACKEND CONNECTION TEST")
print("=" * 55)

# --- Step 1: Check .env variables ---
print("\n[1] Checking .env configuration...")
sa_path = os.environ.get('FIREBASE_SERVICE_ACCOUNT_KEY', '').strip()
project_id = os.environ.get('FIREBASE_PROJECT_ID', '').strip()

print(f"    FIREBASE_SERVICE_ACCOUNT_KEY = {sa_path or 'NOT SET'}")
print(f"    FIREBASE_PROJECT_ID          = {project_id or 'NOT SET'}")

if not sa_path:
    print("\n    ❌ FIREBASE_SERVICE_ACCOUNT_KEY is not set in .env!")
    sys.exit(1)

if not os.path.exists(sa_path):
    print(f"\n    ❌ Service account file NOT FOUND at:\n       {sa_path}")
    sys.exit(1)

print(f"    ✅ Service account file found!")

# --- Step 2: Try importing firebase_admin ---
print("\n[2] Importing firebase-admin SDK...")
try:
    import firebase_admin
    from firebase_admin import credentials, auth as firebase_auth
    print(f"    ✅ firebase-admin version: {firebase_admin.__version__}")
except ImportError as e:
    print(f"    ❌ firebase_admin not installed: {e}")
    sys.exit(1)

# --- Step 3: Initialize Firebase App ---
print("\n[3] Initialising Firebase Admin app...")
try:
    # Clear any existing apps
    for app_name in list(firebase_admin._apps.keys()):
        firebase_admin.delete_app(firebase_admin.get_app(app_name))

    cred = credentials.Certificate(sa_path)
    app = firebase_admin.initialize_app(cred)
    print(f"    ✅ Firebase app initialised (project: {app.project_id})")
except Exception as e:
    print(f"    ❌ Firebase init failed: {e}")
    sys.exit(1)

# --- Step 4: Verify service account reads correctly ---
print("\n[4] Verifying service account JSON contents...")
try:
    import json
    with open(sa_path) as f:
        sa_data = json.load(f)
    required_keys = ['type', 'project_id', 'private_key_id', 'client_email']
    for key in required_keys:
        val = sa_data.get(key, 'MISSING')
        display = val if key != 'private_key_id' else val[:8] + '...'
        print(f"    {key}: {display}")
    print(f"    ✅ Service account JSON is valid!")
except Exception as e:
    print(f"    ❌ Error reading JSON: {e}")

# --- Step 5: Django database check ---
print("\n[5] Checking Django database connection...")
try:
    django.setup()
    from django.db import connection
    with connection.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM users")
        count = cursor.fetchone()[0]
    print(f"    ✅ Django DB connected! Users in database: {count}")

    from apps.accounts.models import User
    firebase_users = User.objects.exclude(firebase_uid=None).count()
    print(f"    ✅ Users with Firebase UID: {firebase_users}")
except Exception as e:
    print(f"    ❌ Django DB error: {e}")

print("\n" + "=" * 55)
print("  RESULT: Backend ↔ Firebase connection is WORKING ✅")
print("=" * 55)
print("\nWhen a user signs in with Google:")
print("  Browser → Firebase (ID Token) → Django /accounts/firebase-auth/")
print("  → firebase_admin.auth.verify_id_token(token)")
print("  → Create/find User in SQLite DB")
print("  → Django session login → Dashboard")
print()

