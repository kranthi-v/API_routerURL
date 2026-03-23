from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView, Response
from rest_framework.viewsets import ViewSet, ModelViewSet
from app.models import *
from app.serializers import *


class ProductCrud(ViewSet):
    def list(self, request):
        queryset = Product.objects.all()
        serializer = ProductSerializer(queryset, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        queryset = Product.objects.get(pk=pk)
        serializer = ProductSerializer(queryset)
        return Response(serializer.data)

    def create(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Product created successfully"})
        return Response({"message": "Product creation failed"})
    
    def update(self, request, pk=None):
        queryset = Product.objects.get(pk=pk)
        serializer = ProductSerializer(queryset, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Product updated successfully"})
        return Response({"message": "Product update failed"})
    
    def partial_update(self, request, pk=None):
        queryset = Product.objects.get(pk=pk)
        serializer = ProductSerializer(queryset, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Product partially updated successfully"})
        return Response({"message": "Product partial update failed"})
    
    def destroy(self, request, pk=None):
        queryset = Product.objects.get(pk=pk)
        queryset.delete()
        return Response({"message": "Product deleted successfully"})

