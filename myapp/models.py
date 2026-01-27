from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class ColaCola(models.Model):
    class Type(models.TextChoices):
        classic = "classic","Odatiy",
        zero = "zero","Shakarsiz"
    desc = models.TextField(blank=True,null=True)
    price = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    image = models.ImageField(upload_to="myapp")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_ad = models.DateTimeField(auto_now=True)