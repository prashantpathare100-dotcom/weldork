from django.db import models

# Create your models here.
class Basic_info(models.Model):
    name = models.CharField(max_length=500)
    email = models.EmailField()
    mobile = models.CharField(max_length=10)
    password=models.CharField(max_length=100)
    dob= models.CharField(max_length=100)
    gender=models.CharField(max_length=200)
    address= models.TextField()
    facebook=models.CharField(max_length=500)
    twitter=models.CharField(max_length=500)
    youtube= models.CharField(max_length=500)
    linkedin= models.CharField(max_length=500)
    
class Slider(models.Model):
    slider_title = models.CharField(max_length=200)
    slider_image=models.ImageField(upload_to="static/admin/images")

class About(models.Model):
    heading = models.CharField(max_length=500)
    heading_description = models.CharField(max_length=100)
    quality_1 = models.CharField(max_length=500)
    quality_2 = models.CharField(max_length=500)
    sub_quality_1 = models.CharField(max_length=500)
    sub_quality_2 = models.CharField(max_length=500)
    sub_quality_3 = models.CharField(max_length=500)
    qlt_title = models.CharField(max_length=500)
    about_image = models.ImageField(upload_to="static/admin/images",default="")   

class Features(models.Model):
    heading = models.CharField(max_length= 500)
    discription = models.CharField(max_length= 1000)
    icon = models.CharField(max_length= 500)


class Why_choose(models.Model):
    title=models.CharField(max_length=500)
    discription=models.CharField(max_length=1000)
    Satisfied_Clients = models.IntegerField()
    Complete_Projects = models.IntegerField()
    experience = models.IntegerField()
    work_done = models.IntegerField()
    image = models.ImageField(upload_to="static/admin/images/")

class Service(models.Model):
    service_title = models.CharField(max_length=500)
    service_image = models.ImageField(upload_to="static/admin/images/")
    service_description = models.CharField(max_length=1000)

class Weldork_team (models.Model):
    name=models.CharField(max_length=1000)
    position=models.CharField(max_length=1000)
    facebook =models.CharField(max_length=1000)
    linkedin =models.CharField(max_length=1000)
    x =models.CharField(max_length=1000)
    instagram =models.CharField(max_length=1000)
    profile = models.ImageField(upload_to="static/admin/images/")

class Testimonial(models.Model):
    name= models.CharField(max_length=1000)
    profession=models.CharField(max_length=1000)
    review=models.TextField()
    profile= models.ImageField(upload_to="static/admin/images/")