
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls), 
    path("", include("contas.urls")), # raiz -> tela de login
    path("app/", include(("loto.urls", "loto"), namespace="loto")),  # <- importante
    # demais apps
    path("cadastro/", include("cadastro.urls")),
    path("impressoes/", include("impressoes.urls")),
    path("relatorio/", include("relatorios.urls")),
    path("sistema/", include("sistema.urls")),

]
