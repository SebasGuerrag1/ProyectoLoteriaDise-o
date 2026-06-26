from django.contrib import admin
from .models import NumeroLoteria


@admin.register(NumeroLoteria)
class NumeroLoteriaAdmin(admin.ModelAdmin):
    """Configuración del panel de administración para NumeroLoteria V2."""

    list_display = ('numero', 'fecha')
    list_filter = ('fecha',)
    search_fields = ('numero',)
    ordering = ('-fecha',)
