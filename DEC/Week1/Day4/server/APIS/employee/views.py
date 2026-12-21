from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import EmployeeSerilizer
from .models import Employee
from rest_framework.pagination import LimitOffsetPagination

# Create your views here.
@api_view(['POST'])
def create_employee(request):
    
    ser = EmployeeSerilizer(data = request.data)
    
    if ser.is_valid():
        ser.save()
        
        return Response({
            'status' : True ,
            'message' : "Employee Added successfully ",
            'data' : ser.data 
        })
    
    return Response({
        'status' : False,
        'message' : "Employee not added",
        'error' : ser.errors
    })
    
@api_view(['GET'])
def get_employee(request):
    
    res = Employee.objects.all()
      
    search = request.query_params.get("search")
    
    if search:
        res  = res.filter(name__icontains = search) | res.filter(city__icontains = search)
    
    
    gender = request.query_params.get("gender")
    
    if gender:
        res = res.filter(gender__iexact = gender)
        
    
    paginator = LimitOffsetPagination()
    paginator.default_limit = 10
    paginator.max_limit = 100
    
    employee_paginate = paginator.paginate_queryset(res, request)
    
    final_res = EmployeeSerilizer(employee_paginate, many = True)
    
    return Response({
        'status' : True,
        'message' :'Employee data get succesfully',
        'data' : final_res.data
    })    
    
    