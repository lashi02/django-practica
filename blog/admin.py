from django.contrib import admin
from .models import Category, Post

# Register your models here.
class CategoryAdmin(admin.ModelAdmin):
    readonly_fields = ('created', 'updated') #Para q solo se lea esos campos de la base de datos
    list_display = ('name', )

class PostAdmin(admin.ModelAdmin):
    readonly_fields = ('created', 'updated') #Para q solo se lea esos ampos de la base de datos
    list_display = ('title', 'published', 'author')
    search_fields = ('title', ) #Para q aparesca una barra de busqueda 
    date_hierarchy = "published" #Para navegar entre fechas dentro del admin
    list_filter = ('author__username', 'categories__name') #Para que exista un filtro al lado en el panel q mustre todo lo senialado
    

#Para registrar el modelo de Category en el panel de administrador
#Se registra Category q es el q hicimos en el modelo e importamos y CAtegoryAdmin q es donde estan las fechas q creamos arriba 
admin.site.register(Category, CategoryAdmin)  
admin.site.register(Post, PostAdmin)  









