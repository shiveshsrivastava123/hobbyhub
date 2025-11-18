from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse, Http404
from django.urls import reverse
from .forms import UserRegisterForm, HobbyGroupForm, EventForm
from .models import HobbyGroup, Event

def home(request):
    groups = HobbyGroup.objects.all()
    return render(request, 'hobbyhub/home.html', {'groups': groups})

@login_required
def group_list(request):
    groups = request.user.hobby_groups.all()
    return render(request, 'hobbyhub/group_list.html', {'groups': groups})

@login_required
def group_detail(request, group_id):
    group = get_object_or_404(HobbyGroup, id=group_id)
    if request.user not in group.members.all() and request.user != group.created_by:
        raise Http404("You are not a member of this group.")
    events = group.event_set.all()
    return render(request, 'hobbyhub/group_detail.html', {'group': group, 'events': events})

@login_required
def create_group(request):
    if request.method == 'POST':
        form = HobbyGroupForm(request.POST)
        if form.is_valid():
            group = form.save(commit=False)
            group.created_by = request.user
            group.save()
            group.members.add(request.user)  
            messages.success(request, 'Group created!')
            return redirect('group_detail', group_id=group.id)
    else:
        form = HobbyGroupForm()
    return render(request, 'hobbyhub/group_form.html', {'form': form})

@login_required
def join_group(request, group_id):
    group = get_object_or_404(HobbyGroup, id=group_id)
    if request.user not in group.members.all():
        group.members.add(request.user)
        messages.success(request, 'Joined group!')
    return redirect('group_detail', group_id=group.id)

@login_required
def create_event(request, group_id):
    group = get_object_or_404(HobbyGroup, id=group_id)
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.group = group
            event.created_by = request.user
            event.save()
            messages.success(request, 'Event created!')
            return redirect('group_detail', group_id=group.id)
    else:
        form = EventForm()
    return render(request, 'hobbyhub/event_form.html', {'form': form, 'group': group})

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created!')
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'hobbyhub/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'hobbyhub/login.html')

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def profile(request):
    return render(request, 'hobbyhub/profile.html')

def members_group(request, group_id):
    group = get_object_or_404(HobbyGroup, id=group_id)
    return render(request, 'hobbyhub/members.html', {'group': group})