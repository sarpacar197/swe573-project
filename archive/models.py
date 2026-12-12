from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import models
from django.urls import reverse


class User(AbstractUser):
    bio = models.TextField(blank=True)
    region = models.CharField(max_length=100, blank=True)


def validate_photo_size(photo):
    if photo.size > 5 * 1024 * 1024:
        raise ValidationError('Photo must be 5 MB or smaller.')


class Craft(models.Model):
    class CraftType(models.TextChoices):
        CARPET = 'carpet', 'Carpet'
        KILIM = 'kilim', 'Kilim'
        POTTERY = 'pottery', 'Pottery'
        WEAVING = 'weaving', 'Weaving'
        EMBROIDERY = 'embroidery', 'Embroidery'
        WOODWORK = 'woodwork', 'Woodwork'
        METALWORK = 'metalwork', 'Metalwork'
        GLASS = 'glass', 'Glass'
        BASKETRY = 'basketry', 'Basketry'
        OTHER = 'other', 'Other'

    title = models.CharField(max_length=200)
    description = models.TextField()
    craft_type = models.CharField(max_length=20, choices=CraftType.choices)
    region = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='crafts/', validators=[validate_photo_size])
    materials = models.CharField(max_length=200, blank=True)
    technique = models.CharField(max_length=200, blank=True)
    # Main colour as a hex code like #7a1f1f, picked in the form
    color = models.CharField(max_length=7, blank=True, validators=[RegexValidator('^#[0-9a-fA-F]{6}$')])
    # Where the craft comes from, empty if unknown
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True,
                                   validators=[MinValueValidator(-90), MaxValueValidator(90)])
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True,
                                    validators=[MinValueValidator(-180), MaxValueValidator(180)])
    contributor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='crafts')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('craft_detail', args=[self.pk])


class Story(models.Model):
    craft = models.ForeignKey(Craft, on_delete=models.CASCADE, related_name='stories')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='stories')
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f'{self.author} on {self.craft}'


# One piece of a craft that has several, e.g. the lid of a jug
class Part(models.Model):
    craft = models.ForeignKey(Craft, on_delete=models.CASCADE, related_name='parts')
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name


class Follow(models.Model):
    follower = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following')
    following = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['follower', 'following'], name='unique_follow'),
            models.CheckConstraint(condition=~models.Q(follower=models.F('following')), name='no_self_follow'),
        ]

    def __str__(self):
        return f'{self.follower} follows {self.following}'
