from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Craft, Follow, Story, User


@admin.register(User)
class ArchiveUserAdmin(UserAdmin):
    # Show the two extra profile fields on the user edit page
    fieldsets = UserAdmin.fieldsets + (('Profile', {'fields': ('bio', 'region')}),)


@admin.register(Craft)
class CraftAdmin(admin.ModelAdmin):
    list_display = ['title', 'craft_type', 'region', 'contributor', 'created_at']
    list_filter = ['craft_type']
    search_fields = ['title', 'region', 'contributor__username']


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ['craft', 'author', 'created_at']
    search_fields = ['body', 'craft__title', 'author__username']


@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display = ['follower', 'following', 'created_at']
