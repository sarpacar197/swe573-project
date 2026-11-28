from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.views.generic import CreateView, DetailView, ListView

from .forms import SignUpForm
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


class CraftDetailView(DetailView):
    model = Craft


class CraftCreateView(LoginRequiredMixin, CreateView):
    model = Craft
    fields = ['title', 'description', 'craft_type', 'region', 'photo']

    def form_valid(self, form):
        form.instance.contributor = self.request.user
        return super().form_valid(form)
