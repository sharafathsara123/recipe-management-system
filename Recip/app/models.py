from django.db import models

# Create your models here.

class Category(models.Model):
    name=models.CharField()
    description=models.TextField()
    created_on=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Recipe(models.Model):
   category = models.ForeignKey(Category,on_delete=models.CASCADE,null=True,blank=True)
   title=models.CharField()
   ingredients=models.TextField()
   steps=models.TextField()
   prep_time=models.IntegerField()
   cook_time=models.IntegerField()
   difficulty=models.CharField(choices=[('Easy','Easy'),('Medium','Medium'),('Hard','Hard')])
   created_on=models.DateTimeField()
   image=models.ImageField(upload_to='image')
   recipe_file=models.FileField(upload_to='file')

   def __str__(self):
       return self.title
   
class Chef(models.Model):
    name =models.CharField()
    email=models.EmailField()
    phone=models.IntegerField()
    experience=models.IntegerField()
    profile_photo=models.ImageField(upload_to='photo')

    def __str__(self):
        return self.name
class ChefRecipe(models.Model):
    chef=models.ForeignKey(Chef,on_delete=models.CASCADE,null=True,blank=True)
    recipe=models.ForeignKey(Recipe,on_delete=models.CASCADE,null=True,blank=True)
    created_date=models.DateField()

    
