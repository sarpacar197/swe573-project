from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import redirect_to_login
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import CraftFilterForm, CraftForm, PartForm, SignUpForm, StoryForm
from .models import Craft, Follow, User


def signup(request):
    form = SignUpForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('home')
    return render(request, 'registration/signup.html', {'form': form})


# Used by the craft list page and the API
def filter_crafts(params):
    crafts = Craft.objects.all()
    if params.get('craft_type'):
        crafts = crafts.filter(craft_type=params['craft_type'])
    if params.get('region'):
        crafts = crafts.filter(region__icontains=params['region'])
    if params.get('search'):
        # Q(...) | Q(...) means title OR description
        crafts = crafts.filter(Q(title__icontains=params['search']) | Q(description__icontains=params['search']))
    return crafts


# Map pins for the crafts that have a location
def make_pins(crafts):
    return [
        {'title': c.title, 'region': c.region, 'photo': c.photo.url, 'url': c.get_absolute_url(),
         'lat': float(c.latitude), 'lon': float(c.longitude)}
        for c in crafts if c.latitude is not None and c.longitude is not None
    ]


class CraftListView(ListView):
    model = Craft
    paginate_by = 12

    def get_queryset(self):
        return filter_crafts(self.request.GET)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(filter_form=CraftFilterForm(self.request.GET), **kwargs)
        # Only the crafts shown on this page
        context['pins'] = make_pins(context['craft_list'])
        return context


class FeedView(LoginRequiredMixin, CraftListView):
    template_name = 'archive/feed.html'

    def get_queryset(self):
        # Crafts whose contributor has the current user among their followers
        return Craft.objects.filter(contributor__followers__follower=self.request.user)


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
    form_class = CraftForm

    def form_valid(self, form):
        form.instance.contributor = self.request.user
        return super().form_valid(form)


class CraftUpdateView(LoginRequiredMixin, UpdateView):
    model = Craft
    form_class = CraftForm

    # Only the contributor can edit, others get 404
    def get_queryset(self):
        return Craft.objects.filter(contributor=self.request.user)


class CraftDeleteView(LoginRequiredMixin, DeleteView):
    model = Craft
    success_url = reverse_lazy('home')

    # Only the contributor can delete, others get 404
    def get_queryset(self):
        return Craft.objects.filter(contributor=self.request.user)


@login_required
def add_part(request, pk):
    # Only the contributor can add parts, others get 404
    craft = get_object_or_404(Craft, pk=pk, contributor=request.user)
    form = PartForm(request.POST or None)
    if form.is_valid():
        form.instance.craft = craft
        form.save()
        return redirect(craft)
    return render(request, 'archive/part_form.html', {'craft': craft, 'form': form})


def craft_map(request):
    return render(request, 'archive/map.html', {'pins': make_pins(Craft.objects.all())})


def profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    is_following = (
        request.user.is_authenticated
        and profile_user.followers.filter(follower=request.user).exists()
    )
    return render(request, 'archive/profile.html', {
        'profile_user': profile_user, 'is_following': is_following,
    })


@login_required
@require_POST
def toggle_follow(request, username):
    target = get_object_or_404(User, username=username)
    if target != request.user:
        follow, created = Follow.objects.get_or_create(follower=request.user, following=target)
        if not created:
            follow.delete()
    return redirect('profile', username)
