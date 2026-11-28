from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Story, User


# UserCreationForm uses Django's default User, so point it to our custom User
class SignUpForm(UserCreationForm):
    email = forms.EmailField()

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['username', 'email']


class StoryForm(forms.ModelForm):
    class Meta:
        model = Story
        fields = ['body']
        labels = {'body': 'How is it made?'}
