from django.urls import path
from .views import *

urlpatterns = [
    path('category/',category_details,name='cate'),
     path('category/edit/<int:ct_id>/',edit_category, name="edit_cat"),
    path('category/del/<int:ct_id>/',delete_category, name="del_cat"),
    path('recipe/',recipe_details,name='recipes'),
    path('recipe/api/getall/',recipe_getall),
    path('recipe/edit/<int:re_id>/',recipe_edit, name="edit_re"),
    path('recipe/del/<int:re_id>/',delete_recipe, name="del_re"),
    path("chefs/",chef_details, name="chefs"),
    path("edit-chef/<int:ch_id>/",edit_chef, name="edit_ch"),
    path('chef/del/<int:ch_id>/',delete_chef , name="del_ch"),
    path('chefrecipe/',chefrecipe_details, name="chefrecpe"),
    path('dashboard/',fillter_view,name="dashboard"),
    path('category/api/getall/',category_getall)

]