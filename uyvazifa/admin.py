from django.contrib import admin
from .models import Maktab, Oquvchi, Oqituvchi, Gurux
# Register your models here.

@admin.register(Maktab)
class MaktabAdmin(admin.ModelAdmin):
    list_display = ("nomi", "direktor", "yaratilgan_vaxti")
    search_fields = ("nomi",)

@admin.register(Oquvchi)
class OquvchiAdmin(admin.ModelAdmin):
    list_display = ("ism","familiya")
    search_fields = ("ism",)
    
@admin.register(Oqituvchi)
class OqituvchiAdmin(admin.ModelAdmin):
    list_display = ("ism","familiya")
    search_fields = ("ism",)
    
@admin.register(Gurux)
class GuruxAdmin(admin.ModelAdmin):
    list_display = ("nomi","ustoz")
    search_fields = ("nomi",)