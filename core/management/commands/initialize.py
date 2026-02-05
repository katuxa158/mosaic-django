from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from accounts.models import Role
from django.db import IntegrityError

User = get_user_model()


class Command(BaseCommand):
    help = 'Инициализация проекта: создание ролей и суперпользователя'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Начало инициализации проекта...'))

        self.stdout.write('Создание ролей...')
        roles_created = self.create_roles()

        self.stdout.write('Создание суперпользователя...')
        superuser_created = self.create_superuser()

        if roles_created or superuser_created:
            self.stdout.write(self.style.SUCCESS('Инициализация завершена успешно!'))
        else:
            self.stdout.write(self.style.WARNING('Инициализация уже была выполнена ранее'))

    def create_roles(self):
        roles = [
            {'name': Role.GUEST, 'display': 'Гость'},
            {'name': Role.USER, 'display': 'Пользователь'},
            {'name': Role.ADMIN, 'display': 'Администратор'},
        ]

        created = False
        for role_data in roles:
            role, created_now = Role.objects.get_or_create(
                name=role_data['name']
            )
            if created_now:
                self.stdout.write(
                    self.style.SUCCESS(f'Роль "{role_data["display"]}" создана')
                )
                created = True
            else:
                self.stdout.write(
                    self.style.WARNING(f'Роль "{role_data["display"]}" уже существует')
                )

        return created

    def create_superuser(self):
        if User.objects.filter(is_superuser=True).exists():
            existing_superuser = User.objects.filter(is_superuser=True).first()
            self.stdout.write(
                self.style.WARNING(f'Суперпользователь "{existing_superuser.username}" уже существует')
            )
            return False

        username = 'admin'
        email = 'admin@mosaic.ru'
        password = 'admin'

        try:
            admin_role = Role.objects.get(name=Role.ADMIN)

            User.objects.create_superuser(
                username=username,
                email=email,
                password=password,
                name='Администратор',
                role=admin_role
            )

            self.stdout.write(self.style.SUCCESS(f'Суперпользователь создан'))

            return True

        except Role.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('Ошибка: роль Admin не найдена. Сначала создайте роли.')
            )
            return False
        except IntegrityError as exception:
            self.stdout.write(
                self.style.ERROR(f'Ошибка при создании суперпользователя: {exception}')
            )
            return False