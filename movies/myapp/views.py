from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from myapp.serializers import Movieserialiser
from myapp.models import Movie
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from rest_framework import viewsets
class MovieApiview(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = Movieserialiser

# class Getall(APIView):
#     def get(self,request):
#         s=Movie.objects.all()
#         stu=Movieserialiser(s,many=True)
#         return Response(stu.data,status=status.HTTP_200_OK)
#     def post(self,request):
#         s=Movieserialiser(data=request.data)
#         if s.is_valid():
#             s.save()
#             return Response(s.data,status=status.HTTP_201_CREATED)
# class Detail(APIView):
#     def get(self,request,pk):
#         try:
#             s=Movie.objects.get(id=pk)
#         except:
#             raise Http404
#         stu=Movieserialiser(s)
#         return Response(stu.data,status=status.HTTP_200_OK)
# class Edit(APIView):
#     def post(self,request,pk):
#         try:
#             s=Movie.objects.get(id=pk)
#         except:
#             raise Http404
#         stu=Movieserialiser(s,data=request.data)
#         if stu.is_valid():
#             stu.save()
#             return Response(stu.data,status=status.HTTP_201_CREATED)
# class Delete(APIView):
#     def get(self,request,pk):
#         try:
#             s=Movie.objects.get(id=pk)
#         except:
#             raise Http404
#         s.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
