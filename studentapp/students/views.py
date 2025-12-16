from django.http import Http404
from django.shortcuts import render
from rest_framework.views import APIView

# Create your views here.

#function based
#Class based: API View,Mixins,Generics,viewsets
#API view table for reading all records from Student table
from students.models import Student
from students.serializers import StudentSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view

# @api_view(['GET','POST'])
# def StudentList(request):#non primary key based
#     if(request.method=="GET"):
#         s=Student.objects.all()#reads all student records from table Student
#         stu=StudentSerializer(s,many=True)#Converts it into JSON using Serializer Class
#         return Response(stu.data,status=status.HTTP_200_OK)#sends response as Json into clinet
#     #API view for creating a new record in Student Table
#     if(request.method=="POST"):
#         s=StudentSerializer(data=request.data)#deserliaztion/converts json to django formt using StudentSerialiser Class
#         if s.is_valid():
#             s.save()
#             return Response(s.data,status=status.HTTP_201_CREATED)

# class StudentList(APIView):
#     def get(self,request):
#         s = Student.objects.all()  # reads all student records from table Student
#         stu = StudentSerializer(s, many=True)  # Converts it into JSON using Serializer Class
#         return Response(stu.data, status=status.HTTP_200_OK)  # sends response as Json into clinet
#     def post(self,request):
#         s = StudentSerializer(
#             data=request.data)  # deserliaztion/converts json to django formt using StudentSerialiser Class
#         if s.is_valid():
#             s.save()
#             return Response(s.data, status=status.HTTP_201_CREATED)
#now using api view with class mixins
from rest_framework import mixins,generics
class StudentList(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    query_set=Student.objects.all()
    serializer_class=StudentSerializer
    def get(self,request):
        return self.list(request)
    def post(self,request):
        return self.create(request)
#primary key based:
#api
# @api_view(['GET','PUT','DELETE'])
# def StudentDetail(request,pk):
#         try:
#             s=Student.objects.get(id=pk)
#         except:
#             return Response(status=status.HTTP_404_NOT_FOUND)
#         if (request.method == "GET"):#reads a specific record
#             stu=StudentSerializer(s)
#             return Response(stu.data,status=status.HTTP_200_OK)
#         #api view for updating a record inside a studentTable
#         if(request.method=="PUT"):#updates a specific record
#             stu=StudentSerializer(s,data=request.data)
#             if stu.is_valid():
#                 return Response(stu.data,status=status.HTTP_201_CREATED)
#         if(request.method=="DELETE"):#deletes a specific record
#             s.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)

# class  StudentDetail(APIView):
#     def get_object(self,request,pk):
#         try:
#             return Student.objects.get(id=pk)
#         except:
#             raise Http404
#     def get(self,request,pk):
#         s=self.get_object(request,pk)
#         stu=StudentSerializer(s)
#         return Response(stu.data,status=status.HTTP_200_OK)
#     def put(self,request,pk):
#         s=self.get_object(self,request,pk)
#         stu=StudentSerializer(s,data=request.data)
#         if stu.is_valid():
#             stu.save()
#             return Response(stu.data,status=status.HTTP_201_CREATED)
#     def delete(self,request,pk):
#         s=self.get_object(self,request,pk)
#         s.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
class StudentDetail(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    query_set = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)

    def delete(self, request, pk):
        return self.destroy(request, pk)

