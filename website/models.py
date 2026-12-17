from django.db import models

# Create your models here.
class Appoinment(models.Model):
    name = models.CharField(max_length=1000)
    email= models.EmailField()
    mobile= models.IntegerField()
    choose_service = models.CharField(max_length=500)
    message= models.TextField()

class Newsletter(models.Model):
    email= models.EmailField()

class Contact(models.Model):
    name =models.CharField(max_length=1000)
    email =models.EmailField()
    mobile =models.IntegerField()
    subject =models.CharField(max_length=1000)
    message =models.TextField()