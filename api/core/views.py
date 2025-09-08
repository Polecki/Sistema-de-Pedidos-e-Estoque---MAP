from django.shortcuts import render
from django.http import JsonResponse
from rest_framework import generics
from .models import Produto
from .serializers import ProdutoSerializer


class ProdutoCreateView(generics.ListCreateAPIView):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer    
    
def ping(request):
    return JsonResponse({"status": "ok", "service": "api"})