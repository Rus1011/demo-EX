from django.db import migrations
from django.contrib.auth.hashers import make_password
from django.utils import timezone


def create_users_and_tasks(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Task = apps.get_model('task', 'Task')

    hashed_password = make_password('password123')

    if not User.objects.filter(username='admin').exists():
        admin = User.objects.create(
            username='admin',
            password='admin',
            email='admin@example.com',
            is_staff=True,
            is_superuser=True,
            first_name='Администратор',
            last_name='Главный',
        )
    else:
        admin = User.objects.get(username='admin')

    if not User.objects.filter(username='ivan').exists():
        ivan = User.objects.create(
            username='ivan',
            password=hashed_password,
            email='ivan@example.com',
            first_name='Иван',
            last_name='Иванов',
        )
    else:
        ivan = User.objects.get(username='ivan')


    if not User.objects.filter(username='maria').exists():
        maria = User.objects.create(
            username='maria',
            password=hashed_password,
            email='maria@example.com',
            first_name='Мария',
            last_name='Петрова',
        )
    else:
        maria = User.objects.get(username='maria')

    if not User.objects.filter(username='petr').exists():
        petr = User.objects.create(
            username='petr',
            password=hashed_password,
            email='petr@example.com',
            first_name='Пётр',
            last_name='Сидоров',
        )
    else:
        petr = User.objects.get(username='petr')

    if not Task.objects.filter(owner=ivan).exists():
        tasks_ivan = [
            # Статус (Новая)
            ('Купить продукты', 'Молоко, хлеб, яйца', 'todo'),
            ('Сдать отчёт', 'Квартальный отчёт по практике', 'todo'),
            ('Записаться к врачу', 'Терапевт, кабинет 305', 'todo'),
            # Статус (В работе)
            ('Сделать практику', 'Доделать Django-проект', 'in_progress'),
            ('Выучить Django', 'Раздел про Class-based views', 'in_progress'),
            ('Написать тесты', 'Минимум 6 тестов в tests.py', 'in_progress'),
            # Статус (Выполнена)
            ('Настроить виртуалку', 'Создать .venv и установить Django', 'done'),
            ('Создать проект', 'django-admin startproject config .', 'done'),
            ('Сделать модели', 'Task с owner, title, status', 'done'),
        ]
        for title, desc, status in tasks_ivan:
            Task.objects.create(
                owner=ivan,
                title=title,
                description=desc,
                status=status,
            )

    if not Task.objects.filter(owner=maria).exists():
        tasks_maria = [
            ('Подготовить презентацию', 'Для защиты практики', 'in_progress'),
            ('Купить подарок', 'Дню рождения коллеги', 'todo'),
            ('Помыть посуду', 'Срочно', 'done'),
        ]
        for title, desc, status in tasks_maria:
            Task.objects.create(
                owner=maria,
                title=title,
                description=desc,
                status=status,
            )

    if not Task.objects.filter(owner=petr).exists():
        Task.objects.create(
            owner=petr,
            title='Разобраться с Git',
            description='Научиться делать push в GitHub',
            status='in_progress',
        )


def reverse_func(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    User.objects.filter(username__in=['admin', 'ivan', 'maria', 'petr']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('task', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_users_and_tasks, reverse_func),
    ]