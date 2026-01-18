from django.contrib.auth import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Profile


class UserRegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('email','username','password1','password2')

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('ism','familya','tug_sana','foto','nomer','bio')

class PasswordForm(forms.Form):
    password1 = forms.CharField(label='Passwort',widget=forms.PasswordInput())
    password2 = forms.CharField(label='Password confirmation',widget=forms.PasswordInput())

    def validata(self,form):
        password1 = form['password1']
        password2 = form['password2']
        if password1 != password2:
            raise forms.ValidationError('Kodlar birhil bolishi shart')
        return form