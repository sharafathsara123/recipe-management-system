from django.shortcuts import render ,HttpResponse ,redirect
from .models import *
# from .forms import *
from  django.db.models import F, Q ,Count,Sum,Avg, Max, Min
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import *
from rest_framework.views import APIView

# Create your views here.



# @api_view(['GET'])
# def student_list(request):
#    data=student.objects.values()
#    return JsonResponse(list(data),safe=False)

class studentView(APIView):
   def get(self,request):
      std=student.objects.all()
      std_serial=studentserializer(std,many=True)
      return Response(std_serial.data)
   
   def post(self,request):
        std=studentserializer(data=request.data)
        if std.is_valid():
            std.save()
            return Response({'msg':'data save','data':std.data})
        else:
            return Response({'error':std.errors})
        
class student_edti_d(APIView): 
   def get(self,request,id):
       std=student.objects.get(id=id)
       std_serial=studentserializer(std)
       return Response(std_serial.data)

   def put(self,request,id):
       std=student.objects.get(id=id)
       std_serials=studentserializer(instance=std,data=request.data)
       if std_serials.is_valid():
           std_serials.save()
           return Response({'msg':'updated','data':std_serials.data})
       else:
           return Response(std_serials.errors)
       
   def delete(self,request,id):
       std=student.objects.get(id=id)
       std.delete()
       return Response('delete')

