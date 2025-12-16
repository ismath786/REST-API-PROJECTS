from django.template.context_processors import request
from rest_framework import serializers
from books.models import BookModel
from django.contrib.auth.models import User
class BookSerializer(serializers.ModelSerializer):
    image=serializers.ImageField(required=False)
    image_url=serializers.SerializerMethodField('get_image_url')
    class Meta:
        model=BookModel
        fields="__all__"
    def get_image_url(self,obj):
        request = self.context.get('request')
        photo_url = obj.image.url
        return request.build_absolute_uri(photo_url)
class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model=User
        fields=['username','password','first_name','last_name','email']
    def create(self, validated_data):
        u=User.objects.create_user(**validated_data)
        u.save()
        return u


