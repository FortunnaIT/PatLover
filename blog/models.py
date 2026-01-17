from django.db import models

# Create your models here.
class Reklama(models.Model):
    name = models.CharField(max_length=100)
    name2 =models.CharField(max_length=100,null=True,blank=True)
    text = models.TextField()
    img = models.ImageField()

    def __str__(self):
        return self.name

class Malumot(models.Model):
    text = models.TextField()
    text2 = models.TextField(null=True,blank=True)
    img = models.ImageField(upload_to="")
    img2 = models.ImageField(null=True,blank=True, upload_to="")
    img3 = models.ImageField(null=True,blank=True,upload_to="")


    def __str__(self):
        return self.text

class Xizmatlar(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField()
    narx = models.DecimalField(max_digits=20 ,decimal_places=2,null=True,blank=True)
    text1 = models.TextField(null=True,blank=True)
    text2 = models.TextField(null=True,blank=True)
    text3 = models.TextField(null=True,blank=True)
    text4 = models.TextField(null=True,blank=True)

    def __str__(self):
        return self.name

class Malumot2(models.Model):
    name = models.CharField(max_length=100)
    text = models.TextField(null=True,blank=True)
    img = models.ImageField()
    def __str__(self):
        return self.name

class Yangilanishlar(models.Model):
    name = models.CharField(max_length=100)
    text = models.TextField()
    img = models.ImageField()
    def __str__(self):
        return self.name

class Ishchilar(models.Model):
    name = models.CharField(max_length=100)
    text = models.TextField(null=True,blank=True)
    img = models.ImageField()