from django.shortcuts import render

def usuarios(request):
    return render(request,'sistema/usuarios.html')


def configuracoes(request):
    return render(request,'sistema/configuracoes.html')