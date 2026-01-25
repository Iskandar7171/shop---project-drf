from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Maktab(models.Model):
    nomi = models.CharField(max_length=25)
    ishga_tushgan_vaxti = models.DateTimeField(auto_now_add=True)
    rasm = models.ImageField(upload_to="uyvazifa/")
    direktor = models.ForeignKey(User,on_delete=models.CASCADE)
    yaratilgan_vaxti = models.DateTimeField(auto_now_add=True)
    ozgargan_vaxti = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.nomi
    
    
class Oquvchi(models.Model):
    ism = models.CharField(max_length=20)
    familiya = models.CharField(max_length=20)
    yosh = models.IntegerField(default=0)
    tugulgan_kun = models.IntegerField(default=0)
    maktab = models.ForeignKey(Maktab,on_delete=models.CASCADE)
    yaratilgan_vaxti = models.DateTimeField(auto_now_add=True)
    ozgargan_vaxti = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.ism} | {self.familiya}"
    
class Oqituvchi(models.Model):
    ism = models.CharField(max_length=20)
    familiya = models.CharField(max_length=20)
    yosh = models.IntegerField(default=0)
    tugulgan_kun = models.IntegerField(default=0)
    maktab = models.ManyToManyField(Maktab)
    yaratilgan_vaxti = models.DateTimeField(auto_now_add=True)
    ozgargan_vaxti = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.ism} | {self.familiya}"
    
class Gurux(models.Model):
    nomi = models.CharField(max_length=25)
    ustoz = models.ForeignKey(Oqituvchi,on_delete=models.CASCADE)
    boshlanish_vaxti = models.DateTimeField(auto_now_add=True)
    tugash_vaxti = models.DateTimeField(auto_now=True)
    dars_vaxti = models.IntegerField(default=15)
    
    def __str__(self):
        return f"{self.nomi} | {self.ustoz}"