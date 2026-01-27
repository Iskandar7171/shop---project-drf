from django.db import models

class Market(models.Model):
    name = models.CharField(max_length=30)
    address = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def str(self):
        return self.name


class Phone(models.Model):
    name = models.CharField(max_length=20)
    info = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    market = models.ForeignKey(Market, on_delete=models.CASCADE, related_name='phones')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def str(self):
        return self.name
    

class Laptop(models.Model):
    name = models.CharField(max_length=25)
    info = models.TextField()
    price = models.DecimalField(max_digits=20, decimal_places=5)
    market = models.ForeignKey(Market, on_delete=models.CASCADE, related_name='laptops')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def str(self):
        return self.name