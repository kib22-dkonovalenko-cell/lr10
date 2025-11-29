from django.shortcuts import render
from .models import Client, Car, Repair

def index(request):
    context = {
        'clients': Client.objects.all(),
        'cars': Car.objects.all(),
        'repairs': Repair.objects.all(),
    }
    return render(request, 'service/index.html', context)