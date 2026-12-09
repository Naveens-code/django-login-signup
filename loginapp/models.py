from django.db import models

# Create your models here.

class Userdetails(models.Model):
    name = models.CharField(max_length=15)
    number = models.CharField(max_length=15,unique=True)
    email=models.EmailField(unique=True)
    password = models.CharField(max_length=15)


    def __str__(self):
        return self.name  

        