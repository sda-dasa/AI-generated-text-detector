# config/settings.py

# Конфигурация BERT API
BERT_API_URL = "http://localhost:5000/api/v1/predict"

# Параметры валидации текста
TEXT_VALIDATION = {
    'min_length': 300,
    'max_length': 10000,
    'min_russian_ratio': 0.5,  # Минимум 50% русского текста
}

ALLOWED_HOSTS = ['localhost', '127.0.0.1', '0.0.0.0']

# Настройки CSRF
CSRF_TRUSTED_ORIGINS = [
    'http://localhost:8000',
    'http://127.0.0.1:8000',
]

# Для отладки
DEBUG = False

# Для работы с AJAX
CSRF_COOKIE_HTTPONLY = False  # Позволяет JS читать CSRF токен
CSRF_USE_SESSIONS = False

ROOT_URLCONF = 'ai_analyzer.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS' : ['C:\\Users\\Даша\\PycharmProjects\\project\\detector\\templates\\'],
        'APP_DIRS': True
    }
]

LOGGING = {
    'version': 1,
    'disable_existing_loggers': True,
    'filters': {
        'require_debug_false': {
            '()': 'django.utils.log.RequireDebugFalse',
        },
        'require_debug_true': {
            '()': 'django.utils.log.RequireDebugTrue',
        },
    },
    'formatters': {
        'django.server': {
            '()': 'django.utils.log.ServerFormatter',
            'format': '[{server_time}] {message}',
            'style': '{',
        }
    },
    'handlers': {
        'console': {
            'level': 'INFO',
            #'filters': ['require_debug_true'],
            'class': 'logging.StreamHandler',
        },
        'django.server': {
            'level': 'INFO',
            'class': 'logging.StreamHandler',
            'formatter': 'django.server',
        },
        'mail_admins': {
            'level': 'ERROR',
            #'filters': ['require_debug_false'],
            'class': 'django.utils.log.AdminEmailHandler'
        }
    },
    'loggers': {
        'django': {
            'handlers': ['console', 'mail_admins'],
            'level': 'INFO',
        },
        'django.server': {
            'handlers': ['django.server'],
            'level': 'INFO',
            'propagate': False,
        },
    }
}
