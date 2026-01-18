from django.urls import path, include
from django.views.generic import detail

from .views import index, about, blog, booking, contact, price, service, single, deteil, XizmatlarCreate, \
    XizmatlarUpdate, XizmatlarDelete
from django.contrib import admin

urlpatterns = [
    path('',index,name='index'),
    path('about/',about,name='about'),
    path('blog/',blog,name='blog'),
    path('booking/',booking,name='booking'),
    path('contact/',contact,name='contact'),
    path('price/',price,name='price'),
    path('service/',service,name='service'),
    path('single/',single,name='single'),
    path('deteil/<int:id>/',deteil,name='deteil'),
    path('xizmatlar/create/',XizmatlarCreate.as_view(),name='create'),
    path('xizmatlar/update/<int:pk>/',XizmatlarUpdate.as_view(),name='update'),
    path('xizmatlar/delete/<int:pk>/',XizmatlarDelete.as_view(),name='delete'),
]