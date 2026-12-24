from django.shortcuts import render
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny, IsAuthenticated 
from .serializers import RegisterSerializer
from .models import UserProfile
from django.contrib.auth.models import User

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    
    ser_res = RegisterSerializer(data = request.data)
    
    if ser_res.is_valid():
        user = ser_res.save()
        
        UserProfile.objects.create(user=user)
        
        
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
    
@api_view(['GET'])    
@permission_classes([IsAuthenticated])
def profile(request):
    
    user = request.user
    profile = request.user.profile
    
    return Response({
        'status':True,
        'message':'Profile get successfully',
        'username': user.username,
        'email': user.email,
        'address': profile.address,
        'gender': profile.gender,
    })
    
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    request.user.auth_token.delete()
    return Response({
        'status':True,
        'message':'Logout Success'
    })    
    
    
@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_user_profile(request, user_id):
    
    try:
        user = User.objects.get(id = user_id)
        profile = user.profile
    
    except User.DoesNotExist:
        return Response({
            'status': False,
            'message':'User not found'
        })    
    
    except UserProfile.DoesNotExist:
        return Response({
            'status':False,
            'message':'User Profile not found'
        })    
    
    if request.user.id != user_id:
        return Response({
            'status':False,
            'message':'Not allow to edit other user profile'
        })
    
    address = request.data.get("address")
    gender = request.data.get("gender")
    
    if gender not in UserProfile.Gender.values:
        return ("Invalid Gender")
    
    profile.address = address
    profile.gender = gender
    profile.save()
    
    return Response("Profile updated successfully")    