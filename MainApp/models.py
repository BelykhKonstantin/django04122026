from django.db import models

# Create your models here.

class Color(models.Model):
    name = models.CharField(max_length=32)
    def __repr__(self):
      return f'{self.__class__.__name__}({self.name})'
    
    def __str__(self):
      return f'{self.name.capitalize()}'   

class Item(models.Model):
 name = models.CharField(max_length=100)
 brand = models.CharField(max_length=100)
 count = models.PositiveIntegerField()
 description = models.CharField(max_length=300,default="Отсутсвует")
 colors = models.ManyToManyField(to=Color)

 def __str__(self):
  return f'{self.name}({self.brand})'