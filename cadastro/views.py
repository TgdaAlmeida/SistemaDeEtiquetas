from django.shortcuts import render
from django.urls import path



def layouts(request):
    return render(request,'cadastro/layouts.html')

def campos_layouts(request):
    return render(request,'cadastro/campos_layouts.html')