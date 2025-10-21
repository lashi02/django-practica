from django import forms

#FORMULRIO PARA LOS CONTACTOS 
class ContactForm(forms.Form):
    name = forms.CharField(required= True, widget= forms.TextInput
        (attrs ={'class': "form-control", 'placeholder': "Nombre"})) #Todos estos atributos son del html forms


    mail = forms.EmailField(required= True, widget= forms.EmailInput(
        attrs ={'class': "form-control", 'placeholder': "Correo Electronico"}))

    content = forms.CharField(required= True, widget= forms.Textarea(
        attrs ={'class': "form-control", 'placeholder': "Deja su comentario"}))











