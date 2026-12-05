"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework.authtoken.views import obtain_auth_token

from archive import api, views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.CraftListView.as_view(), name='home'),
    path('map/', views.craft_map, name='map'),
    path('feed/', views.FeedView.as_view(), name='feed'),
    path('crafts/new/', views.CraftCreateView.as_view(), name='craft_create'),
    path('crafts/<int:pk>/', views.craft_detail, name='craft_detail'),
    path('crafts/<int:pk>/edit/', views.CraftUpdateView.as_view(), name='craft_edit'),
    path('crafts/<int:pk>/delete/', views.CraftDeleteView.as_view(), name='craft_delete'),
    path('crafts/<int:pk>/parts/new/', views.add_part, name='add_part'),
    path('users/<str:username>/', views.profile, name='profile'),
    path('users/<str:username>/follow/', views.toggle_follow, name='toggle_follow'),
    path('accounts/signup/', views.signup, name='signup'),
    # Django's built-in login, logout and password views
    path('accounts/', include('django.contrib.auth.urls')),
    path('api/auth/register/', api.RegisterView.as_view()),
    path('api/auth/token/', obtain_auth_token),
    path('api/crafts/', api.CraftListView.as_view()),
    path('api/crafts/<int:pk>/', api.CraftDetailView.as_view()),
    path('api/crafts/<int:pk>/stories/', api.StoryListView.as_view()),
    path('api/users/<str:username>/', api.UserDetailView.as_view()),
    path('api/users/<str:username>/follow/', api.FollowView.as_view()),
    path('api/feed/', api.FeedView.as_view()),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view()),
]

# Serve uploaded photos locally (only works when DEBUG is on)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
