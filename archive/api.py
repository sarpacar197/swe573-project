from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import Craft, User
from .serializers import CraftSerializer, RegisterSerializer, StorySerializer, UserSerializer


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class UserDetailView(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    lookup_field = 'username'


class CraftListView(generics.ListCreateAPIView):
    queryset = Craft.objects.all()
    serializer_class = CraftSerializer

    def perform_create(self, serializer):
        serializer.save(contributor=self.request.user)


class CraftDetailView(generics.RetrieveAPIView):
    queryset = Craft.objects.all()
    serializer_class = CraftSerializer


class StoryListView(generics.ListCreateAPIView):
    serializer_class = StorySerializer

    def get_craft(self):
        return get_object_or_404(Craft, pk=self.kwargs['pk'])

    def get_queryset(self):
        return self.get_craft().stories.all()

    def perform_create(self, serializer):
        serializer.save(craft=self.get_craft(), author=self.request.user)
