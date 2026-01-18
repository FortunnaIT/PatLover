from django.contrib.auth import login
from django.contrib.auth.forms import PasswordChangeForm,SetPasswordForm
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from rest_framework.templatetags.rest_framework import data

from .forms import UserRegisterForm, ProfileForm
from .models import Profile


# Create your views here.
def register(request):
    title = 'Register User'
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user)
            login(request, user)
            return redirect('login')
        else:
            return HttpResponseRedirect("Malumot togri emas")
    form = UserRegisterForm()
    return render(request, 'user/register.html', {'form': form})


def profile(request):
    title = 'Profile Edit'
    user = request.user
    try:
        profile = Profile.objects.get(user=user)
    except Profile.DoesNotExist:
        profile = Profile.objects.create(user=user)
    malumot = {
        'user': user,
        'profile': profile,
    }
    return render(request, 'user/profile.html',malumot)

def profile_edit(request):
    title = 'Profile Edit'
    javob = ''
    data = request.POST
    profile = Profile.objects.get(user=request.user)
    form = ProfileForm(instance=profile)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            profile.ism = data['ism']
            profile.familya = data['familya']
            profile.tug_sana = data['tug_sana']
            profile.nomer = data['nomer']
            profile.bio = data['bio']
            profile.foto = request.FILES['foto']
            profile.save()
            return redirect('profile')
        else:
            javob = 'Malumot togri emas'
    return render(request, 'user/profile_edit.html', {'form': form, 'javob': javob})

def password_change(request):
    title = 'Password Change'
    form = SetPasswordForm(user=request.user, data=request.POST or None)
    if request.method == 'POST':
        form = PasswordChangeForm( request.POST)
        if form.is_valid():
            password = request.POST['password1']
            request.user.set_password(password)
            request.user.save()
        return redirect('profile')
    return render(request, 'user/password_change.html', {'title': title, 'form': form})