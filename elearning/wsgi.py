"""
WSGI config for elearning project.
"""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elearning.settings.development')
application = get_wsgi_application()

