import os
from pathlib import Path
from django.templatetags.static import static
from django.utils.translation import gettext_lazy as _
from django.urls import reverse_lazy  # <-- ДОБАВИЛИ ИМПОРТ
from dotenv import load_dotenv

# Читаем переменные окружения из .env (в корне проекта).
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'testing_secret_key')

DEBUG = os.getenv("DJANGO_DEBUG", "False").lower() == "true"

ALLOWED_HOSTS = ["*"]

# Для доступа по локальному IP (если открывать с телефона)
CSRF_TRUSTED_ORIGINS = [
    "http://localhost:8000",
    "http://127.0.0.1:8000",
    "http://192.168.0.0/16",  # все локальные адреса
]

INSTALLED_APPS = [
    'unfold',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'public.apps.PublicConfig',
    'crm.apps.CrmConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    "whitenoise.middleware.WhiteNoiseMiddleware",
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'crm' / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

LOCALE_PATHS = [
    BASE_DIR / "locale",
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

LANGUAGE_CODE = 'ru-RU'

TIME_ZONE = 'Europe/Moscow'

USE_I18N = True

USE_TZ = True

STATIC_URL = 'static/'

STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

STATIC_ROOT = BASE_DIR / 'staticfiles'

# --- Статика через WhiteNoise ---
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# --- Настройка темы админки Unfold ---
UNFOLD = {
    # Названия и заголовки
    "SITE_TITLE": "АвтоСервис | CRM",
    "SITE_HEADER": "АвтоСервис",
    "SITE_SUBHEADER": "Управление и статистика",
    "SITE_URL": "/",

    # Тема: "light", "dark" или "auto" (пользователь сам переключает)
    "THEME": "light",

    # admin css
    "STYLES": [
        lambda request: static("css/admin.css"),
    ],
    
    # Основной цвет (пример: оранжевый, как на вашем сайте)
    "COLORS": {
        "primary": {
            "50": "255 247 237",
            "100": "255 237 213",
            "200": "254 215 170",
            "300": "253 186 116",
            "400": "251 146 60",
            "500": "249 115 22",   # Основной тон
            "600": "234 88 12",
            "700": "194 65 12",
            "800": "154 52 18",
            "900": "120 53 15",
            "950": "67 20 7",
        },
    },
    
    # Скругление углов
    "BORDER_RADIUS": "8px",
    
    # Dashboard
    "DASHBOARD_CALLBACK": "crm.views.dashboard_callback",

    # НАСТРОЙКА БОКОВОГО МЕНЮ
    "SIDEBAR": {
        "show_search": False,  # Оставляем поиск
        "show_all_applications": False,  # Отключаем автоматическое меню, используем наше
        "navigation": [
            {
                "title": _("CRM"),
                "separator": True,
                "items": [
                    {
                        "title": _("Автомобили"),
                        "icon": "directions_car",
                        "link": reverse_lazy("admin:crm_car_changelist"),
                        "link_attrs": {"target": "_blank"},  # <-- ОТКРЫТИЕ В НОВОЙ ВКЛАДКЕ
                    },
                    {
                        "title": _("Заказ-наряды"),
                        "icon": "assignment",
                        "link": reverse_lazy("admin:crm_workorder_changelist"),
                        "link_attrs": {"target": "_blank"},
                    },
                    {
                        "title": _("Клиенты"),
                        "icon": "people",
                        "link": reverse_lazy("admin:crm_client_changelist"),
                        "link_attrs": {"target": "_blank"},
                    },
                    {
                        "title": _("Мастера"),
                        "icon": "engineering",
                        "link": reverse_lazy("admin:crm_master_changelist"),
                        "link_attrs": {"target": "_blank"},
                    },
                    {
                        "title": _("Склад"),
                        "icon": "inventory_2",
                        "link": reverse_lazy("admin:crm_warehouseitem_changelist"),
                        "link_attrs": {"target": "_blank"},
                    },
                    {
                        "title": _("Услуги"),
                        "icon": "construction",
                        "link": reverse_lazy("admin:crm_service_changelist"),
                        "link_attrs": {"target": "_blank"},
                    },
                ],
            },
            {
                "title": _("Пользователи и группы"),
                "separator": True,
                "items": [
                    {
                        "title": _("Пользователи"),
                        "icon": "person",
                        "link": reverse_lazy("admin:auth_user_changelist"),
                        "link_attrs": {"target": "_blank"},
                    },
                ],
            },
            {
                "title": _("Сайт"),
                "separator": True,
                "items": [
                    {
                        "title": _("Заявки"),
                        "icon": "web",
                        "link": reverse_lazy("admin:public_booking_changelist"),
                        "link_attrs": {"target": "_blank"},
                    },
                ],
            },
        ],
    },
}

# --- VK ---
VK_GROUP_TOKEN = os.getenv('VK_GROUP_TOKEN', '')
VK_GROUP_ID = os.getenv('VK_GROUP_ID', '')
VK_OWNER_ID = int(os.getenv('VK_OWNER_ID', '0'))
