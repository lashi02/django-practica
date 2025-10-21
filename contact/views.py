from django.shortcuts import render
from .form import ContactForm #importando el formulario creado

# Create your views here.
def contact(request):
    contact_form = ContactForm() #extrayendo los datos del formulario
    return render(request, 'contact/contact.html', {'form': contact_form})