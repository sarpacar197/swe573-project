import os

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand
from django.db import transaction

from archive.models import Craft, Follow, Story, User

USERS = [
    # username, bio, region
    ('demo_ayse', 'I collect stories about carpets and kilims.', 'Uşak'),
    ('demo_mehmet', 'Interested in tiles, pottery and metalwork.', 'Kütahya'),
    ('demo_test', 'Account for trying the site.', ''),
]

CRAFTS = [
    {
        'contributor': 'demo_ayse', 'title': 'Uşak carpet', 'craft_type': 'carpet', 'region': 'Uşak, Aegean',
        'latitude': '38.680000', 'longitude': '29.410000', 'photo': 'usak_carpet.jpg',
        'description': 'Uşak has been a carpet weaving town since the Ottoman period. Large Uşak carpets with '
                       'medallions and star shapes were sent to Europe and can be seen in Renaissance paintings. '
                       'The carpet in the photo has a large central medallion and dates from the late 16th '
                       'century. Red and dark blue grounds are typical. Carpets are still woven in the town today.',
        'materials': 'Wool for warp, weft and pile; natural dyes such as madder and indigo',
        'technique': 'Hand-knotted pile with the symmetric Turkish knot on a vertical loom',
        'credit': 'Unknown author, public domain, Wikimedia Commons',
    },
    {
        'contributor': 'demo_ayse', 'title': 'Eastern Anatolian kilim', 'craft_type': 'kilim',
        'region': 'Eastern Anatolia', 'latitude': None, 'longitude': None, 'photo': 'kilim.jpg',
        'description': 'A flat-woven kilim from the 20th century, kept in the Yaşar Museum. Kilims have no pile, '
                       'the pattern is made by the coloured weft threads themselves. They were used as floor '
                       'covers, wall hangings, cushions and bags. The geometric shapes repeat across the whole '
                       'piece. The exact village is not known, so it has no place on the map.',
        'materials': 'Wool',
        'technique': 'Slit tapestry weave: each colour is woven back and forth in its own area',
        'credit': 'Koray, CC BY-SA 4.0, Wikimedia Commons',
    },
    {
        'contributor': 'demo_mehmet', 'title': 'Kütahya pottery', 'craft_type': 'pottery', 'region': 'Kütahya',
        'latitude': '39.420000', 'longitude': '29.980000', 'photo': 'kutahya.jpg',
        'description': 'Kütahya has been a centre of tile and pottery making since Ottoman times and many '
                       'workshops are still open. The photo, from the Kütahya City Museum, shows pieces before '
                       'they are painted. After the first firing they are decorated by hand, often with blue, '
                       'turquoise and red flowers. A glaze is put on top and the piece is fired again.',
        'materials': 'Clay, mineral paints, glaze',
        'technique': 'Shaped on a wheel or in a mould, painted under the glaze, fired twice',
        'credit': 'Dosseman, CC BY-SA 4.0, Wikimedia Commons',
    },
    {
        'contributor': 'demo_mehmet', 'title': 'İznik tile', 'craft_type': 'pottery', 'region': 'İznik, Bursa',
        'latitude': '40.430000', 'longitude': '29.720000', 'photo': 'iznik_tile.jpg',
        'description': 'İznik tiles were at their best in the 16th century and cover the walls of Ottoman '
                       'mosques in Istanbul. The body is not ordinary clay but a hard white paste with a lot of '
                       'quartz. The patterns are painted in cobalt blue and turquoise, and from the middle of '
                       'the century also in a bright red. The tile in the photo is from around 1560. Workshops '
                       'in İznik make these tiles again today.',
        'materials': 'Quartz-rich paste, white slip, metal oxide paints, clear glaze',
        'technique': 'Painted under a clear glaze and fired in a kiln',
        'credit': 'Unknown author, public domain, Wikimedia Commons',
    },
    {
        'contributor': 'demo_mehmet', 'title': 'Avanos pottery', 'craft_type': 'pottery',
        'region': 'Avanos, Nevşehir', 'latitude': '38.720000', 'longitude': '34.850000', 'photo': 'avanos.jpg',
        'description': 'Avanos in Cappadocia lies on the Kızılırmak, the "Red River", whose red clay potters have '
                       'used for a very long time. Many workshops are in rooms carved into the soft rock, like '
                       'the one in the photo. Potters still use a kick wheel that they turn with their foot. '
                       'Plain red jugs and painted plates are both made here.',
        'materials': 'Red clay from the Kızılırmak, paint and glaze',
        'technique': 'Thrown on a kick wheel, dried slowly, fired in a kiln',
        'credit': 'Alexey Komarov, CC BY-SA 4.0, Wikimedia Commons',
    },
    {
        'contributor': 'demo_ayse', 'title': 'Hereke carpet', 'craft_type': 'carpet', 'region': 'Hereke, Kocaeli',
        'latitude': '40.790000', 'longitude': '29.620000', 'photo': 'hereke_carpet.jpg',
        'description': 'The carpet workshop in Hereke was set up in the 19th century to make carpets for the '
                       'Ottoman palaces. Hereke is best known for very fine silk carpets with a very high number '
                       'of knots, but wool carpets are woven too. Designs are often floral with detailed borders. '
                       'The carpet in the photo is from the 19th century and is in the Istanbul Carpet Museum; '
                       'the museum does not say whether it is silk.',
        'materials': 'Silk or wool',
        'technique': 'Hand-knotted pile with very small, dense knots',
        'credit': 'Dosseman, CC BY-SA 4.0, Wikimedia Commons',
    },
    {
        'contributor': 'demo_ayse', 'title': 'Sivas carpet', 'craft_type': 'carpet', 'region': 'Sivas',
        'latitude': '39.750000', 'longitude': '37.020000', 'photo': 'sivas_carpet.jpg',
        'description': 'Sivas and the villages around it, such as Şarkışla, have a long tradition of carpet '
                       'weaving. The carpet in the photo is from the 18th or 19th century and is in the Vakıf '
                       'Museum in Ankara. It has a niche shape in the middle, like a prayer rug, with many small '
                       'border bands around it. The colours are strong reds and blues.',
        'materials': 'Wool, natural dyes',
        'technique': 'Hand-knotted pile on a vertical loom',
        'credit': 'Dosseman, CC BY-SA 4.0, Wikimedia Commons',
    },
    {
        'contributor': 'demo_ayse', 'title': 'Bünyan carpet', 'craft_type': 'carpet', 'region': 'Bünyan, Kayseri',
        'latitude': '38.850000', 'longitude': '35.860000', 'photo': 'kayseri_weaving.jpg',
        'description': 'Bünyan and Yahyalı are the two best known carpet weaving towns of Kayseri. The photo is '
                       'from the Ahi Evran Craftsmen Museum in Kayseri and shows a loom with the tools of a '
                       'weaver, such as the comb used to beat each row down. The carpet on the loom is not '
                       'labelled as a Bünyan carpet. Weaving is often done at home on vertical looms.',
        'materials': 'Wool, cotton for the warp',
        'technique': 'Hand-knotted pile; rows are beaten down with a heavy comb',
        'credit': 'Dosseman, CC BY-SA 4.0, Wikimedia Commons',
    },
    {
        'contributor': 'demo_mehmet', 'title': 'Gaziantep copperwork', 'craft_type': 'metalwork',
        'region': 'Gaziantep', 'latitude': '37.070000', 'longitude': '37.380000', 'photo': 'gaziantep_copper.jpg',
        'description': 'Gaziantep has an old coppersmiths\' bazaar where trays, pots and coffee sets are still made '
                       'by hand. The copper sheet is hammered into shape and patterns are cut into the surface. '
                       'Pots used for food are coated with tin on the inside. The photo is from the Saklı Konak '
                       'copper museum in Gaziantep.',
        'materials': 'Copper sheet, tin for the inside of cooking pots',
        'technique': 'Hammered by hand, engraved, tin-lined',
        'credit': 'Dosseman, CC BY-SA 4.0, Wikimedia Commons',
    },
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
    help = 'Adds or updates demo users, crafts, stories and follows. DEMO_PASSWORD is the password of new users.'

    # If something fails halfway, nothing is saved to the database
    @transaction.atomic
    def handle(self, *args, **options):
        users = {}
        for username, bio, region in USERS:
            user, created = User.objects.get_or_create(
                username=username, defaults={'email': f'{username}@example.com', 'bio': bio, 'region': region},
            )
            if created:
                user.set_password(os.environ['DEMO_PASSWORD'])
                user.save()
            users[username] = user

        crafts = {}
        for data in CRAFTS:
            fields = {key: value for key, value in data.items() if key not in ('contributor', 'title', 'photo', 'credit')}
            fields['description'] = f"{data['description']}\n\nPhoto: {data['credit']}"
            with open(settings.BASE_DIR / 'demo_photos' / data['photo'], 'rb') as file:
                # Running the command again updates the text but uploads the photo only once
                crafts[data['title']], _ = Craft.objects.update_or_create(
                    contributor=users[data['contributor']], title=data['title'], defaults=fields,
                    create_defaults={**fields, 'photo': File(file, name=data['photo'])},
                )

        for author, title, body in STORIES:
            Story.objects.get_or_create(author=users[author], craft=crafts[title], body=body)

        for follower, following in FOLLOWS:
            Follow.objects.get_or_create(follower=users[follower], following=users[following])

        self.stdout.write('Demo data added.')
