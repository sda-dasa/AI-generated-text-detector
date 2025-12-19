#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    # Устанавливаем настройки Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ai_analyzer.settings')

    try:
        # Пробуем импортировать django
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Если Django не установлен
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc

    # Выполняем команду из командной строки
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()