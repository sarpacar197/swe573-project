from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import redirect_to_login
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import CreateView, ListView

from .forms import SignUpForm, StoryForm
from .models import Craft


def signup(request):
    form = SignUpForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('home')
    return render(request, 'registration/signup.html', {'form': form})


class CraftListView(ListView):
    model = Craft
    paginate_by = 12


def craft_detail(request, pk):
    craft = get_object_or_404(Craft, pk=pk)
    form = StoryForm(request.POST or None)
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect_to_login(request.path)
        if form.is_valid():
            form.instance.craft = craft
            form.instance.author = request.user
            form.save()
            return redirect(craft)
    return render(request, 'archive/craft_detail.html', {'craft': craft, 'form': form})


class CraftCreateView(LoginRequiredMixin, CreateView):
    model = Craft
    fields = ['title', 'description', 'craft_type', 'region', 'photo']

    def form_valid(self, form):
        form.instance.contributor = self.request.user
        return super().form_valid(form)
