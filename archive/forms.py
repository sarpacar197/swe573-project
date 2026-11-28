from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


# UserCreationForm uses Django's default User, so point it to our custom User
class SignUpForm(UserCreationForm):
    email = forms.EmailField()

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['username', 'email']
