from django.shortcuts import render
from .models import Client, Car, Repair

def index(request):
    context = {
        'student_name': 'Коноваленко Денис Юрійович',
        'group': 'кіб22014б',
        'clients': Client.objects.all(),
        'cars': Car.objects.all(),
        'repairs': Repair.objects.all(),
    }
    return render(request, 'service/index.html', context)