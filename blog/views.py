from django.shortcuts import render
from django.template.defaultfilters import first
from django.views.generic import CreateView,UpdateView,DeleteView

from .models import *
from user.models import *

# Create your views here.
def index(request):
    title = 'PatLover'
    about = Malumot.objects.all().first()
    reklama = Reklama.objects.all()
    xizmatlar = Xizmatlar.objects.all()
    malumot2 = Malumot2.objects.all().first()
    ishchilar = Ishchilar.objects.all()
    Izoh = Coment.objects.all()
    malumot = {
        "title":title,
        "haqida":about,
        "r":reklama,
        "h":xizmatlar,
        "m":malumot2,
        "Ish":ishchilar,
        "I":Izoh,
    }
    return render(request, 'index.html',context=malumot)
def about(request):
    title = 'About'
    malumot = {
        "title":title
    }
    return render(request, 'about.html',context=malumot)
def contact(request):
    title = 'Contact'
    malumot = {
        "title":title
    }
    return render(request, 'contact.html',context=malumot)
def blog(request):
    title = 'Blog'
    malumot = {
        "title":title
    }
    return render(request, 'blog.html',context=malumot)
def booking(request):
    title = 'Booking'
    malumot = {
        "title":title
    }
    return render(request, 'booking.html',context=malumot)
def price(request):
    title = 'Price'
    malumot = {
        "title":title
    }
    return render(request, 'price.html',context=malumot)
def service(request):
    title = 'Service'
    malumot = {
        "title":title
    }
    return render(request, 'service.html',context=malumot)
def single(request):
    title = ''
    malumot = {
        "title":title
    }
    return render(request, 'single.html',context=malumot)

def deteil(request,id):
    title = 'Deteil'
    xizmatlar = Xizmatlar.objects.get(id=id)
    malumot = {
        "title":title,
        "p":xizmatlar,
    }
    return render(request, 'deteil.html',context=malumot)


class XizmatlarCreate(CreateView):
    model = Xizmatlar
    template_name = 'crud/create.html'
    success_url = '/'
    fields = '__all__'


class XizmatlarUpdate(UpdateView):
    model = Xizmatlar
    template_name = 'crud/update.html'
    success_url = '/'
    fields = '__all__'


class XizmatlarDelete(DeleteView):
    model = Xizmatlar
    template_name = 'crud/delete.html'
    success_url = '/'
    fields = '__all__'