from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    bio = models.TextField(blank=True)
    region = models.CharField(max_length=100, blank=True)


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
    photo = models.ImageField(upload_to='crafts/')
    contributor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='crafts')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Story(models.Model):
    craft = models.ForeignKey(Craft, on_delete=models.CASCADE, related_name='stories')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='stories')
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['created_at']
        verbose_name_plural = 'stories'

    def __str__(self):
        return f'{self.author} on {self.craft}'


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
