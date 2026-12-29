from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Blog


class RegisterSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        
    def create(self, validated_data):                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       
        
        user = User.objects.create_user(
            username = validated_data['username'],
            email = validated_data['email'],
            password = validated_data['password']
        )
        
        return user
    

class UserSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = User
        fields = ['id','username', 'email']



class BlogSerializer(serializers.ModelSerializer):
    
    user = UserSerializer(read_only = True)
    
    class Meta:
          model = Blog
          fields = '__all__'
          read_only_fields = ['created_at','updated_at']