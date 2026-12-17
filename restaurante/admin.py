from django.contrib import admin
from .models import Plato, Bebida


@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'disponible')
    list_filter = ('disponible',)
    search_fields = ('nombre', 'descripcion')


@admin.register(Bebida)
class BebidaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'es_alcoholica')
    list_filter = ('es_alcoholica',)
    search_fields = ('nombre',)
