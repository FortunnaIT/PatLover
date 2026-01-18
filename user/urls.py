from django.urls import path, reverse_lazy
from django.contrib.auth.views import LogoutView,LoginView,PasswordChangeView
from .views import register,profile,profile_edit,password_change


urlpatterns = [
     path('user/login/',LoginView.as_view(template_name='user/login.html'),name='login'),
     path('logout/',LogoutView.as_view(template_name='user/logout.html'),name='logout'),
     path('user/register/',register,name='register'),
     path('user/profile/',profile,name='profile'),
     path('user/profile_edit/',profile_edit,name='profile_edit'),

     path('password_change2/',password_change,name='password_change2' ),
]