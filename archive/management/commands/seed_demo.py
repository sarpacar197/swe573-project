import os

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand
from django.db import transaction

from archive.models import Craft, Follow, Story, User

USERS = [
    # username, bio, region
    ('demo_ayse', 'I collect stories about carpets and kilims.', 'Uşak'),
    ('demo_mehmet', 'Interested in tiles and pottery.', 'Kütahya'),
    ('demo_test', 'Account for trying the site.', ''),
]

CRAFTS = [
    # contributor, title, craft type, region, photo, description, photo credit
    ('demo_ayse', 'Uşak carpet', 'carpet', 'Uşak, Aegean', 'usak_carpet.jpg',
     'Wool carpet with a large medallion, late 16th century.',
     'Unknown author, public domain, Wikimedia Commons'),
    ('demo_ayse', 'Eastern Anatolian kilim', 'kilim', 'Eastern Anatolia', 'kilim.jpg',
     'Flat woven kilim from the 20th century, in the Yaşar Museum.',
     'Koray, CC BY-SA 4.0, Wikimedia Commons'),
    ('demo_mehmet', 'Kütahya pottery', 'pottery', 'Kütahya', 'kutahya.jpg',
     'Unpainted pieces before decoration, shown in the Kütahya City Museum.',
     'Dosseman, CC BY-SA 4.0, Wikimedia Commons'),
    ('demo_mehmet', 'İznik tile', 'pottery', 'İznik, Bursa', 'iznik_tile.jpg',
     'Tile from around 1560.',
     'Unknown author, public domain, Wikimedia Commons'),
    ('demo_mehmet', 'Avanos pottery', 'pottery', 'Avanos, Nevşehir', 'avanos.jpg',
     'Plates and vases in a pottery workshop in Avanos, Cappadocia.',
     'Alexey Komarov, CC BY-SA 4.0, Wikimedia Commons'),
]

STORIES = [
    # author, craft title, story
    ('demo_mehmet', 'Uşak carpet',
     'Wool is spun, dyed and tied knot by knot on a vertical loom. Each row is beaten down and the pile is cut short at the end.'),
    ('demo_test', 'Eastern Anatolian kilim',
     'A kilim has no knots. The coloured threads go over and under the warp and turn back where the colour changes.'),
    ('demo_ayse', 'Kütahya pottery',
     'The clay is shaped, dried and fired once. Then it is painted by hand, covered with glaze and fired again.'),
    ('demo_ayse', 'Avanos pottery',
     'Red clay from the Kızılırmak river is shaped on a wheel, dried slowly and fired in a kiln.'),
]

FOLLOWS = [('demo_test', 'demo_ayse'), ('demo_test', 'demo_mehmet'), ('demo_ayse', 'demo_mehmet')]


class Command(BaseCommand):
    help = 'Adds demo users, crafts, stories and follows. DEMO_PASSWORD is the password of the users.'

    # If something fails halfway, nothing is saved to the database
    @transaction.atomic
    def handle(self, *args, **options):
        password = os.environ['DEMO_PASSWORD']
        users = {}
        for username, bio, region in USERS:
            users[username] = User.objects.create_user(
                username=username, email=f'{username}@example.com', password=password,
                bio=bio, region=region,
            )

        crafts = {}
        for contributor, title, craft_type, region, photo, description, credit in CRAFTS:
            with open(settings.BASE_DIR / 'demo_photos' / photo, 'rb') as file:
                crafts[title] = Craft.objects.create(
                    contributor=users[contributor], title=title, craft_type=craft_type, region=region,
                    description=f'{description}\n\nPhoto: {credit}', photo=File(file, name=photo),
                )

        for author, title, body in STORIES:
            Story.objects.create(author=users[author], craft=crafts[title], body=body)

        for follower, following in FOLLOWS:
            Follow.objects.create(follower=users[follower], following=users[following])

        self.stdout.write('Demo data added.')
