from medicare_config.settings import *

DEBUG = False
ALLOWED_HOSTS = ['*']

# Security settings for production
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# Static and media files
STATIC_ROOT = BASE_DIR / 'staticfiles'
