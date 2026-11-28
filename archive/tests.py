from datetime import timedelta

from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.utils import timezone

from .models import Craft, Follow, Story

User = get_user_model()


class UserModelTests(TestCase):
    def test_custom_user_is_used(self):
        self.assertEqual(User._meta.label, 'archive.User')

    def test_create_user_with_bio_and_region(self):
        user = User.objects.create_user(
            username='ayse', password='testpass123', bio='Weaver', region='Uşak'
        )
        self.assertEqual(user.region, 'Uşak')
        self.assertTrue(user.check_password('testpass123'))


class CraftAndStoryTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')
        self.mehmet = User.objects.create_user(username='mehmet', password='testpass123')
        # A file path is enough here; no real file is needed to test the models
        self.craft = Craft.objects.create(
            title='Uşak carpet', description='Wool carpet', craft_type='carpet',
            region='Uşak', photo='crafts/usak.jpg', contributor=self.ayse,
        )

    def test_crafts_are_listed_newest_first(self):
        older = Craft.objects.create(
            title='Kütahya tile', description='Glazed tile', craft_type='pottery',
            region='Kütahya', photo='crafts/tile.jpg', contributor=self.ayse,
        )
        Craft.objects.filter(pk=older.pk).update(created_at=timezone.now() - timedelta(days=1))
        self.assertEqual(list(Craft.objects.all()), [self.craft, older])

    def test_stories_are_listed_oldest_first(self):
        first = Story.objects.create(craft=self.craft, author=self.mehmet, body='First')
        second = Story.objects.create(craft=self.craft, author=self.ayse, body='Second')
        Story.objects.filter(pk=second.pk).update(created_at=timezone.now() + timedelta(days=1))
        self.assertEqual(list(self.craft.stories.all()), [first, second])

    def test_deleting_a_craft_deletes_its_stories(self):
        Story.objects.create(craft=self.craft, author=self.mehmet, body='How it is made')
        self.craft.delete()
        self.assertEqual(Story.objects.count(), 0)


class FollowModelTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')
        self.mehmet = User.objects.create_user(username='mehmet', password='testpass123')

    def test_follow_creates_follower_and_following(self):
        Follow.objects.create(follower=self.ayse, following=self.mehmet)
        self.assertEqual(self.mehmet.followers.count(), 1)
        self.assertEqual(self.ayse.following.count(), 1)

    def test_cannot_follow_same_user_twice(self):
        Follow.objects.create(follower=self.ayse, following=self.mehmet)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Follow.objects.create(follower=self.ayse, following=self.mehmet)

    def test_cannot_follow_yourself(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Follow.objects.create(follower=self.ayse, following=self.ayse)


class AdminTests(TestCase):
    def test_admin_pages_open_for_staff(self):
        admin_user = User.objects.create_superuser(username='admin', password='testpass123')
        self.client.force_login(admin_user)
        for url in ['/admin/archive/user/', '/admin/archive/craft/', '/admin/archive/story/', '/admin/archive/follow/']:
            self.assertEqual(self.client.get(url).status_code, 200, url)


class AuthPageTests(TestCase):
    def test_signup_creates_user_and_logs_in(self):
        response = self.client.post('/accounts/signup/', {
            'username': 'ayse', 'email': 'ayse@example.com',
            'password1': 'Strong-pass-123', 'password2': 'Strong-pass-123',
        })
        self.assertRedirects(response, '/')
        self.assertTrue(User.objects.filter(username='ayse').exists())
        self.assertEqual(int(self.client.session['_auth_user_id']), User.objects.get(username='ayse').pk)

    def test_signup_rejects_taken_username(self):
        User.objects.create_user(username='ayse', password='testpass123')
        response = self.client.post('/accounts/signup/', {
            'username': 'ayse', 'password1': 'Strong-pass-123', 'password2': 'Strong-pass-123',
        })
        self.assertContains(response, 'A user with that username already exists.')

    def test_signup_requires_email(self):
        self.client.post('/accounts/signup/', {
            'username': 'ayse', 'password1': 'Strong-pass-123', 'password2': 'Strong-pass-123',
        })
        self.assertFalse(User.objects.filter(username='ayse').exists())

    def test_login_and_logout(self):
        User.objects.create_user(username='ayse', password='testpass123')
        response = self.client.post('/accounts/login/', {'username': 'ayse', 'password': 'testpass123'})
        self.assertRedirects(response, '/')
        self.client.post('/accounts/logout/')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_login_with_wrong_password_fails(self):
        User.objects.create_user(username='ayse', password='testpass123')
        response = self.client.post('/accounts/login/', {'username': 'ayse', 'password': 'wrong'})
        self.assertEqual(response.status_code, 200)
        self.assertNotIn('_auth_user_id', self.client.session)
