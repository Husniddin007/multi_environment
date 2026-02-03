from .defaults import * # noqa
import os

SECRET_KEY = config('SECRET_KEY', default='django-insecure-grx#m2xtys5e)58-m!it^7$mwnj%i!ppfat&_h^1&reoke^*iz')
print(f'SECRET_KEY: {SECRET_KEY}')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ["*"] 

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# DATABASES = {
#     "default": {
#         "ENGINE": config("DB_ENGINE"),
#         "NAME": config("DB_NAME"),
#         "USER": config("DB_USER"),
#         "PASSWORD": config("DB_PASS"),
#         "HOST": config("DB_HOST"),
#         "PORT": config("DB_PORT")
#     }
# }