from django.contrib import admin
from app.models import *

# Register your models here.
admin.site.register(Chef)
admin.site.register(Recipe)
admin.site.register(Category)
admin.site.register(ChefRecipe)