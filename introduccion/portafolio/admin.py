from django.contrib import admin
from .models import Proyectos, EntradaBlog, Perfil


# Register your models here.
admin.site.register(Perfil)


@admin.register(Proyectos)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'enlace')
    search_fields = ('titulo',)

@admin.register(EntradaBlog)
class EntradaBlogAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha', 'autor')
    search_fields = ('titulo', 'contenido')
    list_filter = ('fecha',)
    date_hierarchy = 'fecha'



