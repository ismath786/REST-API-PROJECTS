from django.shortcuts import render
from django.template.defaultfilters import title
from django.templatetags.i18n import language
from rest_framework import mixins,generics

from books.models import BookModel
from books.serializers import BookSerializer,UserSerializer

# class BookList(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
#     queryset = BookModel.objects.all()
#     serializer_class = BookSerializer
#     def get(self,request):
#         return self.list(request)
#     def post(self,request):
#         return self.create(request)
# class BookDetail(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
#     queryset = BookModel.objects.all()
#     serializer_class = BookSerializer
#     def get(self,request,pk):
#         return self.retrieve(request,pk)
#     def put(self,request,pk):
#         return self.update(request,pk)
#     def delete(self,request,pk):
#         return self.destroy(request,pk)
# class BookList(generics.ListCreateAPIView):
#     queryset = BookModel.objects.all()
#     serializer_class = BookSerializer
#
# class BookDetail(generics.RetrieveUpdateDestroyAPIView):
#     queryset = BookModel.objects.all()
#     serializer_class = BookSerializer
from django.contrib.auth.models import User

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response


class BookAPIView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, ]
    queryset = BookModel.objects.all()
    serializer_class = BookSerializer
class UserAPIView(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class = UserSerializer
from rest_framework.views import APIView
from django.db.models import Q
from rest_framework import status

class SearchAPIView(APIView):

    def get(self,request):
        query=self.request.query_params.get('search')
        if query:
            b=BookModel.objects.filter(Q(title__icontains=query)|Q(author__icontains=query)|Q(language__icontains=query))
            if not b.exists():
                return Response({'msg': "no results found"}, status=status.HTTP_200_OK)
            books=BookSerializer(b,many=True,context={'request':request})
            return Response(books.data,status=status.HTTP_200_OK)
        else:
            return Response({'msg':"no results found"},status=status.HTTP_200_OK)
class LogoutApiView(APIView):
    permission_classes = [IsAuthenticated,]
    def get(self,request):
        self.request.user.auth_token.delete()
        return Response({'msg':'logout successfully'},status=status.HTTP_200_OK)