from django.shortcuts import render

def impressao(request):
    return render(request,'impressao/impressao.html')

def reimpressao(request):
    return render(request,'impressao/reimpressao.html')