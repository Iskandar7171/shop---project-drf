from django.contrib import admin
from .models import Market,Phone,Laptop
# Register your models here.


@admin.register(Market)
class MarketAdmin(admin.ModelAdmin):
    list_display = ['name']



@admin.register(Phone)
class PhoneAdmin(admin.ModelAdmin):
    list_display = ['name']



@admin.register(Laptop)
class LaptopAdmin(admin.ModelAdmin):
    list_display = ['name']
# Register your models here.
