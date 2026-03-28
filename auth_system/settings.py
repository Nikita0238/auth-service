
SECRET_KEY = 'secret'
DEBUG = True

INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'django.contrib.auth',
    'rest_framework',
    'users',
    'permissions',
]

MIDDLEWARE = [
    'django.middleware.common.CommonMiddleware',
    'auth.middleware.AuthMiddleware',
]

ROOT_URLCONF = 'auth_system.urls'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': 'db.sqlite3',
    }
}
