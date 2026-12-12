
import os
import sys

# Project directory containing manage.py
path = '/home/kiokokamundukoi/portfolioweb'

if path not in sys.path:
    sys.path.insert(0, path)

# Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'portfoliowebsite.settings'

# Initialize Django
from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
