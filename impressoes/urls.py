from django.urls import path
from . import views

app_name = "impressoes"

urlpatterns = [
    path("impressao/", views.impressao, name="impressao"),
    path("reimpressao/", views.reimpressao, name="reimpressao"),

]