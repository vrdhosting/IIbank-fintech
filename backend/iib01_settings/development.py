import os
from dotenv import load_dotenv
from .base import *    #noqa (no Quality Assurance) - ignore linter warnings for this line
from .base import BASE_DIR


SECRET_KEY = os.getenv('SECRET_KEY')

DEBUG = os.getenv('DEBUG_FLAG')

SITE_NAME = os.getenv('SITE_NAME')

ALLOWED_HOSTS = ['localhost', '127.0.0.1', '0.0.0.0']


EMAIL_BACKEND = 'djcelery_email.backends.CeleryEmailBackend'
EMAIL_HOST = os.getenv('EMAIL_HOST')
EMAIL_PORT = os.getenv('EMAIL_PORT')
DEFAULT_FROM_EMAIL = os.getenv('DEFAULT_FROM_EMAIL')
DOMAIN=os.getenv('DOMAIN_NAME')

MAX_UPLOAD_SIZE = 5242880  # 5MB