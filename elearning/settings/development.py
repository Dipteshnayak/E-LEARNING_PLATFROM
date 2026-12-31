# elearning/settings/development.py
from .base import *

DEBUG = True
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

# -------------------------------------------------------
# TEMPORARY: Use SQLite so the server can start NOW
# while MySQL credentials are being confirmed.
# Switch back to MySQL in base.py once DB is created.
# -------------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Show emails in console during development
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
