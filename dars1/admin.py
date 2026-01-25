from django.contrib import admin
from django.contrib import admin
from .models import School,Student

@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display = ['name', 'school_type'] 

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name','grade']