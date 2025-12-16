from rest_framework import serializers
from ichu.models import ProductModel
from django.contrib.auth.models import User
class Productserializer(serializers.ModelSerializer):
    class Meta:
        model=ProductModel
        fields="__all__"
class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model=User
        fields=['username','password','first_name','last_name','email']
    def create(self, validated_data):
        u=User.objects.create_user(**validated_data)
        u.save()
        return u
