from django.apps import AppConfig

app_name = 'contact'

class ContactConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'contact'
    verbose_name = 'Gestion de contactos'
