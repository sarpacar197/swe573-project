import os
import tempfile
from base64 import b64decode
from datetime import timedelta
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.test import TestCase, override_settings
from django.utils import timezone

from rest_framework.authtoken.models import Token

from .forms import CraftForm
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


# The smallest valid image: a 1x1 pixel GIF
GIF = b64decode('R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAICRAEAOw==')


# Uploaded test photos go to a temporary folder, not to media/
@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class CraftPageTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')

    def post_craft(self, photo, title='Uşak carpet'):
        return self.client.post('/crafts/new/', {
            'title': title, 'description': 'Wool carpet', 'craft_type': 'carpet',
            'region': 'Uşak', 'photo': photo,
        })

    def test_add_craft_sets_contributor(self):
        self.client.force_login(self.ayse)
        response = self.post_craft(SimpleUploadedFile('usak.gif', GIF))
        craft = Craft.objects.get()
        self.assertRedirects(response, f'/crafts/{craft.pk}/')
        self.assertEqual(craft.contributor, self.ayse)

    def test_add_craft_needs_login(self):
        response = self.client.get('/crafts/new/')
        self.assertRedirects(response, '/accounts/login/?next=/crafts/new/')

    def test_empty_title_is_rejected(self):
        self.client.force_login(self.ayse)
        response = self.post_craft(SimpleUploadedFile('usak.gif', GIF), title='')
        self.assertContains(response, 'This field is required.')
        self.assertEqual(Craft.objects.count(), 0)

    def test_photo_must_be_an_image(self):
        self.client.force_login(self.ayse)
        response = self.post_craft(SimpleUploadedFile('file.pdf', b'not an image'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Craft.objects.count(), 0)

    def test_photo_over_5_mb_is_rejected(self):
        self.client.force_login(self.ayse)
        response = self.post_craft(SimpleUploadedFile('big.gif', GIF + b'0' * 5 * 1024 * 1024))
        self.assertContains(response, 'Photo must be 5 MB or smaller.')
        self.assertEqual(Craft.objects.count(), 0)

    def test_list_shows_12_crafts_per_page(self):
        for i in range(13):
            Craft.objects.create(
                title=f'Craft {i}', description='x', craft_type='carpet',
                region='Uşak', photo='crafts/x.gif', contributor=self.ayse,
            )
        self.assertEqual(len(self.client.get('/').context['craft_list']), 12)
        self.assertEqual(len(self.client.get('/?page=2').context['craft_list']), 1)

    def test_detail_page_shows_craft(self):
        craft = Craft.objects.create(
            title='Uşak carpet', description='Wool carpet', craft_type='carpet',
            region='Uşak', photo='crafts/x.gif', contributor=self.ayse,
        )
        response = self.client.get(f'/crafts/{craft.pk}/')
        self.assertContains(response, 'Wool carpet')
        self.assertContains(response, 'ayse')

    def test_unknown_craft_gives_404(self):
        self.assertEqual(self.client.get('/crafts/999/').status_code, 404)


class StoryPageTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')
        self.craft = Craft.objects.create(
            title='Uşak carpet', description='Wool carpet', craft_type='carpet',
            region='Uşak', photo='crafts/x.gif', contributor=self.ayse,
        )
        self.url = f'/crafts/{self.craft.pk}/'

    def test_logged_in_user_adds_story(self):
        # ayse is also the contributor, so this covers writing on your own craft
        self.client.force_login(self.ayse)
        response = self.client.post(self.url, {'body': 'Knot by knot'})
        self.assertRedirects(response, self.url)
        self.assertEqual(Story.objects.get().author, self.ayse)
        self.assertContains(self.client.get(self.url), 'Knot by knot')

    def test_empty_story_is_rejected(self):
        self.client.force_login(self.ayse)
        response = self.client.post(self.url, {'body': ''})
        self.assertContains(response, 'This field is required.')
        self.assertEqual(Story.objects.count(), 0)

    def test_visitor_sees_login_link_instead_of_form(self):
        response = self.client.get(self.url)
        self.assertContains(response, 'Log in to add a making story.')
        self.assertNotContains(response, 'Add story')

    def test_visitor_cannot_post_story(self):
        response = self.client.post(self.url, {'body': 'Knot by knot'})
        self.assertRedirects(response, f'/accounts/login/?next={self.url}')
        self.assertEqual(Story.objects.count(), 0)


class ProfileAndFollowTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')
        self.mehmet = User.objects.create_user(
            username='mehmet', email='mehmet@example.com', password='testpass123', bio='Potter',
        )

    def test_profile_shows_bio_crafts_and_stories_but_not_email(self):
        for title, contributor in [('Kütahya tile', self.mehmet), ('Uşak carpet', self.ayse)]:
            craft = Craft.objects.create(
                title=title, description='x', craft_type='other', region='x',
                photo='crafts/x.gif', contributor=contributor,
            )
        # The last craft is ayse's, so it can only appear as mehmet's story
        Story.objects.create(craft=craft, author=self.mehmet, body='How it is made')
        response = self.client.get('/users/mehmet/')
        self.assertContains(response, 'Potter')
        self.assertContains(response, 'Kütahya tile')
        self.assertContains(response, 'Uşak carpet')
        self.assertNotContains(response, 'mehmet@example.com')

    def test_unknown_user_gives_404(self):
        self.assertEqual(self.client.get('/users/nobody/').status_code, 404)

    def test_follow_then_unfollow(self):
        self.client.force_login(self.ayse)
        response = self.client.post('/users/mehmet/follow/', follow=True)
        self.assertContains(response, '1 followers')
        self.assertContains(response, 'Unfollow')
        response = self.client.post('/users/mehmet/follow/', follow=True)
        self.assertContains(response, '0 followers')

    def test_cannot_follow_yourself(self):
        self.client.force_login(self.ayse)
        self.client.post('/users/ayse/follow/')
        self.assertEqual(Follow.objects.count(), 0)
        self.assertNotContains(self.client.get('/users/ayse/'), '/users/ayse/follow/')

    def test_visitor_cannot_follow(self):
        self.assertContains(self.client.get('/users/mehmet/'), 'Log in to follow')
        self.client.post('/users/mehmet/follow/')
        self.assertEqual(Follow.objects.count(), 0)

    def test_follow_needs_post(self):
        self.client.force_login(self.ayse)
        self.assertEqual(self.client.get('/users/mehmet/follow/').status_code, 405)


class FeedTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')
        self.mehmet = User.objects.create_user(username='mehmet', password='testpass123')
        self.ali = User.objects.create_user(username='ali', password='testpass123')
        for user in [self.ayse, self.mehmet, self.ali]:
            Craft.objects.create(
                title=f'Craft of {user}', description='x', craft_type='other', region='x',
                photo='crafts/x.gif', contributor=user,
            )

    def test_feed_shows_only_followed_users(self):
        Follow.objects.create(follower=self.ayse, following=self.mehmet)
        self.client.force_login(self.ayse)
        response = self.client.get('/feed/')
        self.assertContains(response, 'Craft of mehmet')
        self.assertNotContains(response, 'Craft of ali')
        self.assertNotContains(response, 'Craft of ayse')

    def test_feed_is_newest_first_and_paginated(self):
        Follow.objects.create(follower=self.ayse, following=self.mehmet)
        for i in range(12):
            newest = Craft.objects.create(
                title=f'Craft {i}', description='x', craft_type='other', region='x',
                photo='crafts/x.gif', contributor=self.mehmet,
            )
        Craft.objects.filter(pk=newest.pk).update(created_at=timezone.now() + timedelta(days=1))
        self.client.force_login(self.ayse)
        page = self.client.get('/feed/').context['craft_list']
        self.assertEqual(len(page), 12)
        self.assertEqual(page[0], newest)

    def test_empty_feed_message(self):
        self.client.force_login(self.ayse)
        self.assertContains(self.client.get('/feed/'), 'You are not following anyone yet.')

    def test_feed_needs_login(self):
        self.assertRedirects(self.client.get('/feed/'), '/accounts/login/?next=/feed/')


class FilterTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')
        self.add('Uşak kilim', 'kilim', 'Uşak, Aegean')
        self.add('Uşak bowl', 'pottery', 'Uşak, Aegean')
        self.add('Kütahya tile', 'pottery', 'Kütahya')

    def add(self, title, craft_type, region):
        Craft.objects.create(
            title=title, description='x', craft_type=craft_type, region=region,
            photo='crafts/x.gif', contributor=self.ayse,
        )

    def titles(self, query):
        return {craft.title for craft in self.client.get('/', query).context['craft_list']}

    def test_filter_by_type(self):
        self.assertEqual(self.titles({'craft_type': 'kilim'}), {'Uşak kilim'})

    def test_filter_by_part_of_region_ignoring_case(self):
        self.assertEqual(self.titles({'region': 'uşak'}), {'Uşak kilim', 'Uşak bowl'})

    def test_filters_combined(self):
        self.assertEqual(self.titles({'craft_type': 'pottery', 'region': 'Uşak'}), {'Uşak bowl'})

    def test_keyword_in_title_or_description(self):
        Craft.objects.filter(title='Kütahya tile').update(description='Painted with cobalt blue')
        self.assertEqual(self.titles({'search': 'bowl'}), {'Uşak bowl'})
        self.assertEqual(self.titles({'search': 'cobalt'}), {'Kütahya tile'})
        self.assertEqual(self.titles({'search': 'uşak', 'craft_type': 'kilim'}), {'Uşak kilim'})

    def test_search_box_in_header_keeps_its_value(self):
        response = self.client.get('/feed/', follow=True)
        self.assertContains(response, 'name="search"')
        response = self.client.get('/', {'search': 'bowl'})
        self.assertContains(response, 'value="bowl"', count=2)

    def test_keyword_search_in_api(self):
        response = self.client.get('/api/crafts/', {'search': 'bowl'})
        self.assertEqual([craft['title'] for craft in response.json()['results']], ['Uşak bowl'])

    def test_no_match_message(self):
        response = self.client.get('/', {'craft_type': 'glass'})
        self.assertContains(response, 'No crafts match your filters.')

    def test_filter_stays_in_next_page_link(self):
        for i in range(12):
            self.add(f'Kilim {i}', 'kilim', 'Uşak')
        response = self.client.get('/', {'craft_type': 'kilim'})
        self.assertContains(response, '?craft_type=kilim&amp;page=2')


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class ApiTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(
            username='ayse', email='ayse@example.com', password='testpass123', bio='Weaver',
        )
        token = Token.objects.create(user=self.ayse)
        self.auth = {'Authorization': f'Token {token.key}'}
        self.craft = Craft.objects.create(
            title='Uşak carpet', description='Wool carpet', craft_type='carpet',
            region='Uşak', photo='crafts/x.gif', contributor=self.ayse,
        )

    def test_register(self):
        response = self.client.post('/api/auth/register/', {
            'username': 'mehmet', 'email': 'mehmet@example.com', 'password': 'Strong-pass-123',
        })
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json(), {'username': 'mehmet', 'email': 'mehmet@example.com'})
        self.assertTrue(User.objects.get(username='mehmet').check_password('Strong-pass-123'))

    def test_register_rejects_bad_data(self):
        good = {'username': 'mehmet', 'email': 'mehmet@example.com', 'password': 'Strong-pass-123'}
        for bad in [{'username': 'ayse'}, {'email': ''}, {'password': '123'}]:
            response = self.client.post('/api/auth/register/', {**good, **bad})
            self.assertEqual(response.status_code, 400, bad)

    def test_token(self):
        response = self.client.post('/api/auth/token/', {'username': 'ayse', 'password': 'testpass123'})
        self.assertEqual(response.json(), {'token': self.ayse.auth_token.key})
        response = self.client.post('/api/auth/token/', {'username': 'ayse', 'password': 'wrong'})
        self.assertEqual(response.status_code, 400)

    def test_list_and_get_crafts(self):
        self.assertEqual(self.client.get('/api/crafts/').json()['count'], 1)
        craft = self.client.get(f'/api/crafts/{self.craft.pk}/').json()
        self.assertEqual(craft['title'], 'Uşak carpet')
        self.assertEqual(craft['contributor'], 'ayse')
        self.assertEqual(self.client.get('/api/crafts/999/').status_code, 404)

    def test_create_craft(self):
        response = self.client.post('/api/crafts/', {
            'title': 'Kilim', 'description': 'x', 'craft_type': 'kilim', 'region': 'Uşak',
            'photo': SimpleUploadedFile('kilim.gif', GIF),
        }, headers=self.auth)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()['contributor'], 'ayse')

    def test_create_craft_rejects_big_photo(self):
        response = self.client.post('/api/crafts/', {
            'title': 'Kilim', 'description': 'x', 'craft_type': 'kilim', 'region': 'Uşak',
            'photo': SimpleUploadedFile('big.gif', GIF + b'0' * 5 * 1024 * 1024),
        }, headers=self.auth)
        self.assertEqual(response.status_code, 400)

    def test_add_and_list_stories(self):
        url = f'/api/crafts/{self.craft.pk}/stories/'
        response = self.client.post(url, {'body': 'Knot by knot'}, headers=self.auth)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()['author'], 'ayse')
        self.assertEqual(self.client.get(url).json()['count'], 1)
        self.assertEqual(self.client.get('/api/crafts/999/stories/').status_code, 404)

    def test_writes_need_token(self):
        self.assertEqual(self.client.post('/api/crafts/').status_code, 401)
        self.assertEqual(self.client.post(f'/api/crafts/{self.craft.pk}/stories/').status_code, 401)

    def test_profile(self):
        self.assertEqual(self.client.get('/api/users/ayse/').json(), {
            'username': 'ayse', 'bio': 'Weaver', 'region': '', 'followers_count': 0, 'following_count': 0,
        })

    def test_filter_crafts(self):
        Craft.objects.create(
            title='Kütahya tile', description='x', craft_type='pottery', region='Kütahya',
            photo='crafts/x.gif', contributor=self.ayse,
        )
        response = self.client.get('/api/crafts/', {'craft_type': 'pottery', 'region': 'kütahya'})
        self.assertEqual([craft['title'] for craft in response.json()['results']], ['Kütahya tile'])

    def test_follow_and_unfollow(self):
        User.objects.create_user(username='mehmet', password='testpass123')
        url = '/api/users/mehmet/follow/'
        self.assertEqual(self.client.post(url, headers=self.auth).status_code, 201)
        self.assertEqual(self.client.post(url, headers=self.auth).status_code, 200)
        self.assertEqual(Follow.objects.count(), 1)
        self.assertEqual(self.client.delete(url, headers=self.auth).status_code, 204)
        self.assertEqual(Follow.objects.count(), 0)

    def test_cannot_follow_yourself(self):
        self.assertEqual(self.client.post('/api/users/ayse/follow/', headers=self.auth).status_code, 400)

    def test_feed(self):
        mehmet = User.objects.create_user(username='mehmet', password='testpass123')
        Craft.objects.create(
            title='Kütahya tile', description='x', craft_type='pottery', region='Kütahya',
            photo='crafts/x.gif', contributor=mehmet,
        )
        self.assertEqual(self.client.get('/api/feed/', headers=self.auth).json()['count'], 0)
        Follow.objects.create(follower=self.ayse, following=mehmet)
        response = self.client.get('/api/feed/', headers=self.auth)
        self.assertEqual([craft['title'] for craft in response.json()['results']], ['Kütahya tile'])

    def test_follow_and_feed_need_token(self):
        self.assertEqual(self.client.post('/api/users/ayse/follow/').status_code, 401)
        self.assertEqual(self.client.get('/api/feed/').status_code, 401)

    def test_swagger_opens(self):
        self.assertEqual(self.client.get('/api/docs/').status_code, 200)
        self.assertContains(self.client.get('/api/schema/'), '/api/users/{username}/follow/')


class AccessibilityTests(TestCase):
    def test_pages_have_language_heading_landmarks_and_alt_text(self):
        ayse = User.objects.create_user(username='ayse', password='testpass123')
        craft = Craft.objects.create(
            title='Uşak carpet', description='x', craft_type='carpet', region='Uşak',
            photo='crafts/x.gif', contributor=ayse,
        )
        self.client.force_login(ayse)
        detail = f'/crafts/{craft.pk}/'
        for url in ['/', detail, '/crafts/new/', '/feed/', '/users/ayse/', '/accounts/login/', '/accounts/signup/']:
            response = self.client.get(url)
            self.assertContains(response, '<html lang="en">')
            for tag in ['<h1>', '<nav>', '<main>']:
                self.assertContains(response, tag, count=1)
        for url in ['/', detail]:
            self.assertContains(self.client.get(url), 'alt="Uşak carpet"')


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class SeedDemoTests(TestCase):
    @patch.dict(os.environ, {'DEMO_PASSWORD': 'testpass123'})
    def test_demo_user_can_log_in_and_has_a_feed(self):
        call_command('seed_demo', verbosity=0)
        self.assertTrue(self.client.login(username='demo_test', password='testpass123'))
        self.assertEqual(len(self.client.get('/feed/').context['craft_list']), 9)
        self.assertEqual(Story.objects.count(), 4)
        self.assertEqual(Craft.objects.filter(latitude__isnull=False).count(), 8)

    @patch.dict(os.environ, {'DEMO_PASSWORD': 'testpass123'})
    def test_running_it_twice_adds_nothing_new(self):
        call_command('seed_demo', verbosity=0)
        call_command('seed_demo', verbosity=0)
        self.assertEqual(Craft.objects.count(), 9)
        self.assertEqual(Story.objects.count(), 4)


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class MapTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')
        self.usak = Craft.objects.create(
            title='Uşak carpet', description='x', craft_type='carpet', region='Uşak', photo='crafts/x.gif',
            contributor=self.ayse, latitude='38.68', longitude='29.41', materials='Wool', technique='Knotting',
        )
        self.no_place = Craft.objects.create(
            title='Unknown kilim', description='x', craft_type='kilim', region='?', photo='crafts/x.gif',
            contributor=self.ayse,
        )

    def form(self, latitude, longitude):
        return CraftForm({
            'title': 'Kilim', 'description': 'x', 'craft_type': 'kilim', 'region': 'Sivas',
            'latitude': latitude, 'longitude': longitude,
        }, {'photo': SimpleUploadedFile('k.gif', GIF)})

    def test_coordinates_out_of_range_are_rejected(self):
        self.assertTrue(self.form('39.75', '37.02').is_valid())
        self.assertFalse(self.form('90.5', '37.02').is_valid())
        self.assertFalse(self.form('39.75', '-180.5').is_valid())

    def test_api_rejects_coordinates_out_of_range(self):
        token = Token.objects.create(user=self.ayse)
        response = self.client.post('/api/crafts/', {
            'title': 'Kilim', 'description': 'x', 'craft_type': 'kilim', 'region': 'Sivas',
            'latitude': '100', 'longitude': '37', 'photo': SimpleUploadedFile('k.gif', GIF),
        }, headers={'Authorization': f'Token {token.key}'})
        self.assertEqual(response.status_code, 400)
        self.assertIn('latitude', response.json())

    def test_map_page_shows_only_crafts_with_coordinates(self):
        response = self.client.get('/map/')
        self.assertEqual(response.status_code, 200)
        titles = [pin['title'] for pin in response.context['pins']]
        self.assertEqual(titles, ['Uşak carpet'])
        self.assertContains(response, 'id="pins"')

    def test_api_has_the_new_fields(self):
        craft = self.client.get(f'/api/crafts/{self.usak.pk}/').json()
        self.assertEqual(craft['latitude'], '38.680000')
        self.assertEqual(craft['longitude'], '29.410000')
        self.assertEqual(craft['materials'], 'Wool')
        self.assertEqual(craft['technique'], 'Knotting')

    def test_detail_page_shows_materials_technique_and_map(self):
        response = self.client.get(f'/crafts/{self.usak.pk}/')
        self.assertContains(response, 'Wool')
        self.assertContains(response, 'id="map"')
        self.assertNotContains(self.client.get(f'/crafts/{self.no_place.pk}/'), 'id="map"')

    def test_only_the_contributor_can_edit(self):
        self.client.force_login(self.ayse)
        self.assertEqual(self.client.get(f'/crafts/{self.usak.pk}/edit/').status_code, 200)
        mehmet = User.objects.create_user(username='mehmet', password='testpass123')
        self.client.force_login(mehmet)
        self.assertEqual(self.client.get(f'/crafts/{self.usak.pk}/edit/').status_code, 404)


class DeleteCraftTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')
        self.mehmet = User.objects.create_user(username='mehmet', password='testpass123')
        self.craft = Craft.objects.create(
            title='Uşak carpet', description='x', craft_type='carpet', region='Uşak',
            photo='crafts/x.gif', contributor=self.ayse,
        )
        self.url = f'/crafts/{self.craft.pk}/delete/'
        self.api = f'/api/crafts/{self.craft.pk}/'

    def token(self, user):
        return {'Authorization': f'Token {Token.objects.create(user=user).key}'}

    def test_contributor_deletes_craft(self):
        self.client.force_login(self.ayse)
        self.assertContains(self.client.get(self.url), 'Delete Uşak carpet?')
        self.assertRedirects(self.client.post(self.url), '/')
        self.assertFalse(Craft.objects.exists())

    def test_other_user_cannot_delete(self):
        self.client.force_login(self.mehmet)
        self.assertEqual(self.client.post(self.url).status_code, 404)
        self.assertTrue(Craft.objects.exists())

    def test_visitor_is_sent_to_login(self):
        self.assertRedirects(self.client.post(self.url), f'/accounts/login/?next={self.url}')

    def test_api_edit_only_by_contributor(self):
        data = '{"title": "New title"}'
        self.assertEqual(self.client.patch(self.api, data, content_type='application/json').status_code, 401)
        response = self.client.patch(self.api, data, content_type='application/json', headers=self.token(self.mehmet))
        self.assertEqual(response.status_code, 403)
        response = self.client.patch(self.api, data, content_type='application/json', headers=self.token(self.ayse))
        self.assertEqual(response.json()['title'], 'New title')

    def test_api_delete_only_by_contributor(self):
        self.assertEqual(self.client.delete(self.api, headers=self.token(self.mehmet)).status_code, 403)
        self.assertEqual(self.client.delete(self.api, headers=self.token(self.ayse)).status_code, 204)
        self.assertFalse(Craft.objects.exists())


class PartTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')
        self.craft = Craft.objects.create(
            title='İznik jug', description='x', craft_type='pottery', region='İznik',
            photo='crafts/x.gif', contributor=self.ayse,
        )
        self.url = f'/crafts/{self.craft.pk}/parts/new/'

    def test_owner_adds_part(self):
        self.client.force_login(self.ayse)
        response = self.client.post(self.url, {'name': 'Lid', 'description': 'Blue tulips.'})
        self.assertRedirects(response, f'/crafts/{self.craft.pk}/')
        page = self.client.get(f'/crafts/{self.craft.pk}/')
        self.assertContains(page, 'Lid')
        self.assertContains(page, 'Add part')

    def test_other_user_cannot_add_part(self):
        mehmet = User.objects.create_user(username='mehmet', password='testpass123')
        self.client.force_login(mehmet)
        self.assertEqual(self.client.post(self.url, {'name': 'Lid', 'description': 'x'}).status_code, 404)
        self.assertNotContains(self.client.get(f'/crafts/{self.craft.pk}/'), 'Add part')

    def test_visitor_is_sent_to_login(self):
        self.assertRedirects(self.client.get(self.url), f'/accounts/login/?next={self.url}')

    def test_parts_in_api(self):
        self.craft.parts.create(name='Lid', description='Blue tulips.')
        response = self.client.get(f'/api/crafts/{self.craft.pk}/')
        self.assertEqual(response.json()['parts'], [{'name': 'Lid', 'description': 'Blue tulips.'}])


class HomeMapTests(TestCase):
    def test_home_map_shows_crafts_with_a_location(self):
        ayse = User.objects.create_user(username='ayse', password='testpass123')
        Craft.objects.create(title='Uşak carpet', description='x', craft_type='carpet', region='Uşak',
                             photo='crafts/x.gif', contributor=ayse, latitude=38.68, longitude=29.41)
        Craft.objects.create(title='Old kilim', description='x', craft_type='kilim', region='East',
                             photo='crafts/y.gif', contributor=ayse)
        response = self.client.get('/')
        self.assertEqual([pin['title'] for pin in response.context['pins']], ['Uşak carpet'])
        self.assertContains(response, 'id="map"')

    def test_no_map_without_locations(self):
        self.assertNotContains(self.client.get('/'), 'id="map"')


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class ColorTests(TestCase):
    def setUp(self):
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')
        self.client.force_login(self.ayse)
        self.craft = Craft.objects.create(title='Uşak carpet', description='x', craft_type='carpet', region='Uşak',
                                          photo=SimpleUploadedFile('x.gif', GIF), contributor=self.ayse)
        self.data = {'title': 'Uşak carpet', 'description': 'x', 'craft_type': 'carpet', 'region': 'Uşak'}

    def test_color_is_optional(self):
        self.client.post(f'/crafts/{self.craft.pk}/edit/', self.data)
        self.craft.refresh_from_db()
        self.assertEqual(self.craft.color, '')
        self.assertNotContains(self.client.get(f'/crafts/{self.craft.pk}/'), 'Main colour')

    def test_color_is_shown_on_the_page_and_in_the_api(self):
        self.client.post(f'/crafts/{self.craft.pk}/edit/', {**self.data, 'color': '#9b2226'})
        self.assertContains(self.client.get(f'/crafts/{self.craft.pk}/'), '#9b2226')
        self.assertEqual(self.client.get(f'/api/crafts/{self.craft.pk}/').json()['color'], '#9b2226')

    def test_wrong_color_is_rejected(self):
        response = self.client.post(f'/crafts/{self.craft.pk}/edit/', {**self.data, 'color': 'red'})
        self.assertEqual(response.status_code, 200)
        self.assertIn('color', response.context['form'].errors)


# FR-11, FR-24 and FR-27 had no test of their own
@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class RequirementTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(username='admin', password='testpass123')
        self.ayse = User.objects.create_user(username='ayse', password='testpass123')
        self.craft = Craft.objects.create(title='Uşak carpet', description='x', craft_type='carpet', region='Uşak',
                                          photo=SimpleUploadedFile('x.gif', GIF), contributor=self.ayse)
        self.story = Story.objects.create(craft=self.craft, author=self.ayse, body='On a loom.')
        self.client.force_login(self.admin)

    def test_unknown_craft_type_is_rejected(self):
        form = CraftForm({'title': 'x', 'description': 'x', 'craft_type': 'spaceship', 'region': 'x'})
        self.assertIn('craft_type', form.errors)

    def test_moderator_edits_content_in_admin(self):
        self.client.post(f'/admin/archive/story/{self.story.pk}/change/',
                         {'craft': self.craft.pk, 'author': self.ayse.pk, 'body': 'Edited.'})
        self.client.post(f'/admin/archive/craft/{self.craft.pk}/change/', {
            'title': 'Edited', 'description': 'x', 'craft_type': 'carpet', 'region': 'Uşak', 'contributor': self.ayse.pk})
        self.story.refresh_from_db()
        self.craft.refresh_from_db()
        self.assertEqual([self.story.body, self.craft.title], ['Edited.', 'Edited'])

    def test_moderator_deletes_content_in_admin(self):
        self.client.post(f'/admin/archive/story/{self.story.pk}/delete/', {'post': 'yes'})
        self.assertFalse(Story.objects.exists())
        self.client.post(f'/admin/archive/craft/{self.craft.pk}/delete/', {'post': 'yes'})
        self.assertFalse(Craft.objects.exists())

    def test_moderator_deactivates_user_in_admin(self):
        page = self.client.get(f'/admin/archive/user/{self.ayse.pk}/change/')
        # Send the form back as it is, without the "active" tick
        data = {k: v for k, v in page.context['adminform'].form.initial.items() if isinstance(v, str)}
        joined = self.ayse.date_joined
        data.update({'date_joined_0': joined.strftime('%Y-%m-%d'), 'date_joined_1': joined.strftime('%H:%M:%S')})
        self.client.post(f'/admin/archive/user/{self.ayse.pk}/change/', data)
        self.ayse.refresh_from_db()
        self.assertFalse(self.ayse.is_active)
        self.assertFalse(self.client.login(username='ayse', password='testpass123'))

    def test_no_sale_words_in_the_api(self):
        schema = self.client.get('/api/schema/').content.decode().lower()
        for word in ['price', 'payment', 'auction', 'cart', 'order']:
            self.assertNotIn(word, schema)
