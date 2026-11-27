"""
WSGI config for sistema_educacao project.
"""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sistema_educacao.settings')
application = get_wsgi_application()