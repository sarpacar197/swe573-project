from django.shortcuts import get_object_or_404
from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import generics
from rest_framework.permissions import SAFE_METHODS, AllowAny, BasePermission, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Craft, Follow, User
from .serializers import CraftSerializer, RegisterSerializer, StorySerializer, UserSerializer
from .views import filter_crafts


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class UserDetailView(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    lookup_field = 'username'


class CraftListView(generics.ListCreateAPIView):
    serializer_class = CraftSerializer

    def get_queryset(self):
        return filter_crafts(self.request.query_params)

    # Shows the two filters in Swagger
    @extend_schema(parameters=[OpenApiParameter('craft_type'), OpenApiParameter('region'), OpenApiParameter('search')])
    def get(self, request):
        return super().get(request)

    def perform_create(self, serializer):
        serializer.save(contributor=self.request.user)


class IsContributorOrReadOnly(BasePermission):
    # Anyone can read, only the contributor can change or delete
    def has_object_permission(self, request, view, obj):
        return request.method in SAFE_METHODS or obj.contributor == request.user


class CraftDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Craft.objects.all()
    serializer_class = CraftSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsContributorOrReadOnly]


class StoryListView(generics.ListCreateAPIView):
    serializer_class = StorySerializer

    def get_craft(self):
        return get_object_or_404(Craft, pk=self.kwargs['pk'])

    def get_queryset(self):
        return self.get_craft().stories.all()

    def perform_create(self, serializer):
        serializer.save(craft=self.get_craft(), author=self.request.user)


class FeedView(generics.ListAPIView):
    serializer_class = CraftSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Craft.objects.filter(contributor__followers__follower=self.request.user)


class FollowView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(request=None, responses={201: None, 200: None, 400: None})
    def post(self, request, username):
        target = get_object_or_404(User, username=username)
        if target == request.user:
            return Response({'detail': 'You cannot follow yourself.'}, status=400)
        follow, created = Follow.objects.get_or_create(follower=request.user, following=target)
        return Response(status=201 if created else 200)

    @extend_schema(responses={204: None})
    def delete(self, request, username):
        Follow.objects.filter(follower=request.user, following__username=username).delete()
        return Response(status=204)
