from django.db import models

# Create your models here.
class Coment(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField()
    text = models.TextField()
    text2 = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name
