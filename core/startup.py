from django.db import connection
from django.core.management import call_command


def initialize():
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='accounts_role';"
            )
            role_table_exists = cursor.fetchone() is not None

            cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='accounts_user';"
            )
            user_table_exists = cursor.fetchone() is not None

        if role_table_exists and user_table_exists:
            from accounts.models import Role
            from django.contrib.auth import get_user_model

            User = get_user_model()

            if Role.objects.count() == 0 or not User.objects.filter(is_superuser=True).exists():
                call_command('initialize')

    except Exception as exception:
        pass


initialize()