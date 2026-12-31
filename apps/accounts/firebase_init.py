# ============================================================
#  apps/accounts/firebase_init.py
#  Initialises Firebase Admin SDK once at startup.
#  Reads the service-account JSON path from the environment.
# ============================================================
import os
import firebase_admin
from firebase_admin import credentials
from dotenv import load_dotenv

# Load .env so the path is available even before Django settings load
load_dotenv()

_app = None


def get_firebase_app():
    """Return the initialised Firebase App, creating it on first call."""
    global _app
    if _app is not None:
        return _app

    # Already initialised by another call?
    if firebase_admin._apps:
        _app = firebase_admin.get_app()
        return _app

    sa_path = os.environ.get('FIREBASE_SERVICE_ACCOUNT_KEY', '').strip()

    if sa_path and os.path.exists(sa_path):
        cred = credentials.Certificate(sa_path)
    else:
        raise FileNotFoundError(
            f"Firebase service account key not found at: '{sa_path}'\n"
            "Set FIREBASE_SERVICE_ACCOUNT_KEY in your .env file."
        )

    _app = firebase_admin.initialize_app(cred)
    return _app
