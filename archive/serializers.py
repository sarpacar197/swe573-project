from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from .models import Craft, Part, Story, User


class RegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, validators=[validate_password])

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        # create_user hashes the password
        return User.objects.create_user(**validated_data)


class UserSerializer(serializers.ModelSerializer):
    followers_count = serializers.IntegerField(source='followers.count', read_only=True)
    following_count = serializers.IntegerField(source='following.count', read_only=True)

    class Meta:
        model = User
        fields = ['username', 'bio', 'region', 'followers_count', 'following_count']


class PartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Part
        fields = ['name', 'description']


class CraftSerializer(serializers.ModelSerializer):
    contributor = serializers.CharField(source='contributor.username', read_only=True)
    parts = PartSerializer(many=True, read_only=True)

    class Meta:
        model = Craft
        fields = ['id', 'title', 'description', 'craft_type', 'region', 'materials', 'technique', 'color',
                  'latitude', 'longitude', 'photo', 'contributor', 'parts', 'created_at']


class StorySerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Story
        fields = ['id', 'body', 'author', 'created_at']
