from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User


class LoginViewTest(TestCase):
    def setUp(self):
        self.username = 'testuser'
        self.password = 'TestPass123'
        User.objects.create_user(username=self.username, password=self.password)

    def test_login_view_get(self):
        resp = self.client.get(reverse('login192610'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Login')

    def test_login_post_success(self):
        resp = self.client.post(reverse('login192610'), {'username': self.username, 'password': self.password})
        # successful login should redirect (302)
        self.assertIn(resp.status_code, (302, 303))
    def test_login_post_failure(self):
        resp = self.client.post(reverse('login192610'), {'username': 'wrong', 'password': 'bad'})
        # should redirect back to login with error
        self.assertIn(resp.status_code, (302, 303))

    def test_login_redirect_next(self):
        # request login with next param; after successful login should redirect to next
        next_url = reverse('about')
        resp = self.client.post(f"{reverse('login192610')}?next={next_url}", {'username': self.username, 'password': self.password})
        # After successful login, should redirect (302) to given next URL
        self.assertIn(resp.status_code, (302, 303))


class AdminAccessTest(TestCase):
    def setUp(self):
        self.admin_user = User.objects.create_superuser(username='adminuser', email='admin@example.com', password='AdminPass123')
        self.normal_user = User.objects.create_user(username='normal', password='NormalPass123')

    def test_admin_access_denied_for_normal_user(self):
        self.client.login(username='normal', password='NormalPass123')
        resp = self.client.get(reverse('admin_dashboard'))
        # normal user should be redirected away (redirect to home)
        self.assertIn(resp.status_code, (302, 303))

    def test_admin_access_allowed_for_admin(self):
        self.client.login(username='adminuser', password='AdminPass123')
        resp = self.client.get(reverse('admin_dashboard'))
        self.assertEqual(resp.status_code, 200)
from django.test import TestCase

# Create your tests here.
