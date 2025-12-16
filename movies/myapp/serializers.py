from rest_framework import serializers
from myapp.models import Movie
class Movieserialiser(serializers.ModelSerializer):
    class Meta:
        model=Movie
        fields="__all__"