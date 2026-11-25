from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Task

class TaskTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username='user1', password='password123')
        self.user2 = User.objects.create_user(username='user2', password='password123')
        self.task1 = Task.objects.create(owner=self.user1, title='Task 1')
        
        for i in range(12):
            Task.objects.create(owner=self.user1, title=f'Task {i}')

    def test_redirect_without_login(self):
        response = self.client.get(reverse('tasks:list'))
        self.assertEqual(response.status_code, 302)

    def test_task_isolation(self):
        self.client.login(username='user1', password='password123')
        response = self.client.get(reverse('tasks:detail', kwargs={'pk': self.task1.pk}))
        self.assertEqual(response.status_code, 200)

#чужая задача
        self.client.login(username='user2', password='password123')
        response = self.client.get(reverse('tasks:detail', kwargs={'pk': self.task1.pk}))
        self.assertEqual(response.status_code, 404)

    def test_pagination(self):
        self.client.login(username='user1', password='password123')
        response = self.client.get(reverse('tasks:list'))
        self.assertEqual(len(response.context['tasks']), 5)
        self.assertEqual(response.context['paginator'].num_pages, 3)

    def test_create_task(self):
        self.client.login(username='user1', password='password123')
        response = self.client.post(reverse('tasks:create'), {
            'title': 'New Task',
            'status': 'todo'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Task.objects.filter(title='New Task', owner=self.user1).exists())

#остаёмся с ошибкой
    def test_invalid_form(self):
        self.client.login(username='user1', password='password123')
        response = self.client.post(reverse('tasks:create'), {'title': '', 'status': 'todo'})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Task.objects.filter(title='').exists())

#нельзя редачить не своё   
    def test_edit_foreign_task(self):
        self.client.login(username='user2', password='password123')
        response = self.client.post(reverse('tasks:update', kwargs={'pk': self.task1.pk}), {'title': 'Hacked'})
        self.assertEqual(response.status_code, 404)