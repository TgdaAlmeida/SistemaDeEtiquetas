from django.urls import path
from . import views

app_name = "sistema"

urlpatterns = [
    path("usuarios/", views.usuarios, name="usuarios"),
    path("configuracoes/", views.configuracoes, name="configuracoes"),

]