from django.db import models

# Create your models here.

class student(models.Model):
    name=models.CharField()
    age=models.IntegerField()
    phone=models.IntegerField()
    address=models.CharField()

    def __str__(self):
        return self.name