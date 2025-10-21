from django.shortcuts import render
from .models import Service

# Create your views here.
def services(request):
    #Mandando a pedir todos los campos de la base de datos
    service_db = Service.objects.all()
    return render(request, 'services/services.html', {'services': service_db})