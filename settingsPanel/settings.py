
"""
Django settings for settingsPanel project.
"""

from pathlib import Path              # Работа с путями
from decouple import config           # Чтение переменных из .env
import dj_database_url                # Удобная настройка БД через URL

# Базовая директория проекта
BASE_DIR = Path(__file__).resolve().parent.parent

# Секретный ключ Django (обязательно хранить в .env на проде)
SECRET_KEY = config('SECRET_KEY', default='django-insecure-change-me-in-production')

# Режим отладки (True — разработка, False — продакшн)
DEBUG = True

# Разрешённые хосты
ALLOWED_HOSTS = config(
    'ALLOWED_HOSTS',
    default='localhost,127.0.0.1',
    cast=lambda v: [s.strip() for s in v.split(',')]
)

# Подключённые приложения
INSTALLED_APPS = [
    # 'jazzmin',                        # Красивая админка
    'modeltranslation',               # Поддержка переводов моделей

    'django.contrib.admin',           # Админка Django
    'django.contrib.auth',            # Аутентификация
    'django.contrib.contenttypes',    # Типы контента
    'django.contrib.sessions',        # Сессии
    'django.contrib.messages',        # Сообщения
    'django.contrib.staticfiles',     # Статика

    'rest_framework',                 # Django REST Framework
    'drf_spectacular',                # Swagger / OpenAPI
    'corsheaders',                    # CORS для API

    'users',                          # Приложение пользователей
    'Panel_1',            
                                              # Приложение пользователей
    'ckeditor',                       # WYSIWYG редактор
    'ckeditor_uploader',              # Загрузка изображений в CKEditor
]

AUTH_USER_MODEL = 'users.User' # Пользовательская модель пользователя

# Настройки CORS
CORS_ORIGIN_ALLOW_ALL = True # Разрешить все источники (для разработки)
CORS_ALLOW_CREDENTIALS = True # Разрешить отправку куки



# Middleware — обработка запросов/ответов
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',      # Безопасность
    'corsheaders.middleware.CorsMiddleware',              # CORS
    'django.contrib.sessions.middleware.SessionMiddleware',# Сессии
    'django.middleware.locale.LocaleMiddleware',          # Языки
    'django.middleware.common.CommonMiddleware',          # Общая логика
    'django.middleware.csrf.CsrfViewMiddleware',          # CSRF-защита
    'django.contrib.auth.middleware.AuthenticationMiddleware', # Авторизация
    'django.contrib.messages.middleware.MessageMiddleware',     # Сообщения
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # Защита iframe
]

# Главный файл маршрутов
ROOT_URLCONF = 'settingsPanel.urls'

# Настройки шаблонов
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],   # Общая папка шаблонов
        'APP_DIRS': True,                   # templates внутри приложений
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# WSGI для деплоя
WSGI_APPLICATION = 'settingsPanel.wsgi.application'

# База данных: PostgreSQL из .env или SQLite локально
DATABASE_URL = config('DATABASE_URL', default='')

if DATABASE_URL:
    DATABASES = {
        'default': dj_database_url.config(
            default=DATABASE_URL,
            conn_max_age=600,
        )
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

# Кэш (локальный, в памяти)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'unique-snowflake',
    }
}

# Валидаторы паролей
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Язык и часовой пояс
LANGUAGE_CODE = 'ru'
TIME_ZONE = 'Asia/Bishkek'
USE_I18N = True
USE_TZ = True

# Поддерживаемые языки
LANGUAGES = (
    ('ru', 'Русский'),
    ('ky', 'Кыргызский'),
    ('en', 'English'),
)

# Пути к файлам переводов
LOCALE_PATHS = [BASE_DIR / 'locale']

# Статические файлы
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static'] if (BASE_DIR / 'static').exists() else []

# Медиа-файлы
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Настройки CKEditor
CKEDITOR_UPLOAD_PATH = 'ckeditor/'
CKEDITOR_CONFIGS = {
    'default': {
        'toolbar': 'full',
        'height': 300,
        'width': '100%',
    },
}

# Тип первичного ключа
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Настройки DRF
REST_FRAMEWORK = {
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
}

# Swagger / OpenAPI
SPECTACULAR_SETTINGS = {
    'TITLE': 'Panel API',
    'DESCRIPTION': 'API проекта Panel',
    'VERSION': '1.0.0',
}

# CORS — разрешённые источники
CORS_ALLOWED_ORIGINS = config(
    'CORS_ALLOWED_ORIGINS',
    default='http://localhost:3000,http://127.0.0.1:3000,http://localhost:8000',
    cast=lambda v: [s.strip() for s in v.split(',')]
)

CORS_ALLOW_CREDENTIALS = True

# CSRF доверенные домены
CSRF_TRUSTED_ORIGINS = CORS_ALLOWED_ORIGINS

# Настройки почты
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = config('EMAIL_HOST', default='smtp.gmail.com')
EMAIL_PORT = config('EMAIL_PORT', default=587, cast=int)
EMAIL_USE_TLS = config('EMAIL_USE_TLS', default=True, cast=bool)
EMAIL_HOST_USER = config('EMAIL_HOST_USER', default='')
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD', default='')
DEFAULT_FROM_EMAIL = config('DEFAULT_FROM_EMAIL', default='noreply@panel.local')

# Дополнительная безопасность на продакшене
if not DEBUG:
    SESSION_COOKIE_SECURE = True       # Cookies только по HTTPS
    CSRF_COOKIE_SECURE = True          # CSRF cookie по HTTPS
    SECURE_BROWSER_XSS_FILTER = True   # Защита от XSS
    SECURE_CONTENT_TYPE_NOSNIFF = True # Защита от MIME sniffing

