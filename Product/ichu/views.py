from django.shortcuts import render
from ichu.models import ProductModel
from django.contrib.auth.models import User
from ichu.serializers import Productserializer,UserSerializer
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

# Create your views here.
class ProductApiview(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, ]
    queryset = ProductModel.objects.all()
    serializer_class = Productserializer
class UserAPIView(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class = UserSerializer
class LogoutApiView(APIView):
    permission_classes = [IsAuthenticated,]
    def get(self,request):
        self.request.user.auth_token.delete()
        return Response({'msg':'logout successfully'},status=status.HTTP_200_OK)