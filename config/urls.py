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

from archive import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.CraftListView.as_view(), name='home'),
    path('feed/', views.FeedView.as_view(), name='feed'),
    path('crafts/new/', views.CraftCreateView.as_view(), name='craft_create'),
    path('crafts/<int:pk>/', views.craft_detail, name='craft_detail'),
    path('users/<str:username>/', views.profile, name='profile'),
    path('users/<str:username>/follow/', views.toggle_follow, name='toggle_follow'),
    path('accounts/signup/', views.signup, name='signup'),
    # Django's built-in login, logout and password views
    path('accounts/', include('django.contrib.auth.urls')),
]

# Serve uploaded photos locally (only works when DEBUG is on)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
