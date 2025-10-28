from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    #path('services/', views.services, name='services'), # Me lo lleve para la aplicacion de services
    path('visit/', views.visit, name='visit'),
    #path('contact/', views.contact, name='contact'), #Me lo lleve para la aplicacion de contact
    #path('blog/', views.blog, name='blog'), #Me lo lleve para la aplicacion de blog
    path('history/', views.history, name='history'),
    path('other/', views.other, name='other'),
    
]
