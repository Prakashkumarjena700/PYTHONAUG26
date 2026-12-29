from django.shortcuts import render
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny, IsAuthenticated 
from .serializers import RegisterSerializer, BlogSerializer
from django.contrib.auth.models import User
from rest_framework import status
from .models import Blog

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    
    ser_res = RegisterSerializer(data = request.data)
    
    if ser_res.is_valid():
        user = ser_res.save()
        
        token, _ = Token.objects.get_or_create(user = user)
        
        return Response({
            'status' : True,
            'message' : 'Register Success',
            'token' : token.key,
            'username' : user.username  
        })
    
    return Response(ser_res.errors)

@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    username = request.data.get("username")
    password = request.data.get("password")
    
    if not username or not password:
        return Response({
            'status':False,
            'message':'Please provide both username and password'
        })
        
    user = authenticate(username = username, password=password)    
    
    if user is None:
        return Response({
            'status' : False,
            'message': 'Invalid username or password'
        })
    
    token, _ = Token.objects.get_or_create(user = user)
    
    return Response({
        'status' : True,
        'message' : 'Login Success',
        'token' : token.key,
        'username' : user.username  
    })

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_blog(request):
    
    res = BlogSerializer(data = request.data)
    
    if res.is_valid():
        res.save(user = request.user)

        return Response({
            'status':True,
            'message':"Blog created successfully"
        }, status=status.HTTP_201_CREATED )    
    
    return Response({
        'status':False,
        'message':"Blog created faild",
        'error': res.errors
    }, status=status.HTTP_400_BAD_REQUEST)     
    
@api_view(['GET'])
def get_blogs(request):

    # blogs = Blog.objects.all().order_by('-created_at')
    blogs = Blog.objects.select_related('user').all().order_by('-created_at')
    
    res =  BlogSerializer(blogs,many = True)
    
    return Response({
        'status':True,
        'message':'Got blogs',
        'data': res.data
    }) 
    
@api_view(['GET'])
def get_blog(request,id):
    
    blog = Blog.objects.get(id= id)
    
    res = BlogSerializer(blog)
    
    return Response({
        'status':True,
        'message':'Got blog',
        'data':res.data
    })

@api_view(['GET'])
def get_blogs_by_user(request,user_id):
    
    blogs = Blog.objects.filter(user_id = user_id).order_by('-created_at')
    
    res = BlogSerializer(blogs,many= True)
    
    return Response({
        'status':True,
        'message':"Got user's blogs",
        'data':res.data
    })    
    