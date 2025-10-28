from django.shortcuts import render
from .form import ContactForm #importando el formulario creado

# Create your views here.
def contact(request):
    contact_form = ContactForm() #extrayendo los datos del formulario

    #Para validar los datos del formulario extraidos del usuario
    if request.method == "POST":
        contact_form = ContactForm(data= request.POST) #variable ya con los datos recogidos del usuario
        if contact_form.is_valid():
            name = request.POST.get('name', '')
            mail = request.POST.get('mail', '')
            content = request.POST.get('content ', '')


    return render(request, 'contact/contact.html', {'form': contact_form}) 