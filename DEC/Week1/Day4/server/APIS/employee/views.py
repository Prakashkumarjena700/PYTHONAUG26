from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import EmployeeSerilizer

# Create your views here.
@api_view(['POST'])
def create_employee(request):
    
    
    
    return Response("Les's add employee")