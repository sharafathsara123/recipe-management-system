from django.urls import path
from .views import *

urlpatterns = [
    # path('std/', student_details, name='students'),
    # path('std/api/getall/', student_list),
    path('stud/api//',studentView.as_view()),
    path('std/<int:id>/',student_edti_d.as_view()),
]