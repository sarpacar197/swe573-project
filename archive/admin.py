from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Craft, Follow, Part, Story, User

admin.site.register(User, UserAdmin)
admin.site.register(Story)
admin.site.register(Follow)
admin.site.register(Part)


@admin.register(Craft)
class CraftAdmin(admin.ModelAdmin):
    list_filter = ['craft_type']
    search_fields = ['title', 'region']
