from django.contrib import admin
from .models import ColaCola
# Register your models here.

@admin.register(ColaCola)
class CocaColaAdmin(admin.ModelAdmin):
    list_display = ("desc","price")
    search_fields = ("desc",)

