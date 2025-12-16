from students.models import Student
from rest_framework import serializers
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields="__all__"
#Serializer class is used for serialization/deserialization
#for converting django native to json format
#or for convering from json to django native types