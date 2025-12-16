from rest_framework import serializers
from users.models import RecipieModel,ReviewModel
from django.contrib.auth.models import User
class RecipeSerializer(serializers.ModelSerializer):
    image=serializers.ImageField(required=False)
    image_url = serializers.SerializerMethodField('get_image_url')
    class Meta:
        model=RecipieModel
        fields=['id','recipe_name','instructions','ingredients','mealtype','cuisine','image','image_url']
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
class ReviewSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField('get_name')
    user = serializers.SerializerMethodField('get_user')
    date =serializers.SerializerMethodField('get_date')
    class Meta:
        model=ReviewModel
        fields=['recipe','rating','comments','user','name','date']
    def get_name(self,obj):
        return obj.recipe.recipe_name
    def get_user(self,obj):
        return obj.user.username
    def get_date(self,obj):
        return obj.created.date()