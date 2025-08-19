from django.urls import path
from . import views

app_name = "cadastro"

urlpatterns = [
    path("layouts/", views.layouts, name="layouts"),
    path("campos-layouts/", views.campos_layouts, name="campos_layouts"),
]