from django.contrib import admin
from .models import Service

# Register your models here.
class ServiceAdmin(admin.ModelAdmin):
    readonly_fields = ('created', 'updated') #Para q solo se lea esos ampos de la base de datos
    

#Para registrar el modelo de Service en el panel de administrador
#Se registra Service q es el q hicimos en el modelo e importamos y ServiceAdmin q es donde estan las fechas q creamos arriba 
admin.site.register(Service, ServiceAdmin)  