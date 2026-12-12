from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Craft, Part, Story, User


# UserCreationForm uses Django's default User, so point it to our custom User
class SignUpForm(UserCreationForm):
    email = forms.EmailField()

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['username', 'email']


class CraftForm(forms.ModelForm):
    class Meta:
        model = Craft
        fields = ['title', 'description', 'craft_type', 'region', 'materials', 'technique', 'color', 'photo', 'latitude', 'longitude']
        # Filled by clicking on the map and on the colour buttons
        widgets = {'latitude': forms.HiddenInput, 'longitude': forms.HiddenInput, 'color': forms.HiddenInput}


class StoryForm(forms.ModelForm):
    class Meta:
        model = Story
        fields = ['body']
        labels = {'body': 'How is it made?'}


class PartForm(forms.ModelForm):
    class Meta:
        model = Part
        fields = ['name', 'description']


class CraftFilterForm(forms.Form):
    craft_type = forms.ChoiceField(choices=[('', 'All types')] + Craft.CraftType.choices, required=False)
    region = forms.CharField(required=False)
    # Typed in the search box in the header, kept here so the filters do not drop it
    search = forms.CharField(required=False, widget=forms.HiddenInput)
