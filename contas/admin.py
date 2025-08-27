from django.contrib import admin

# Register your models here.
# contas/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from .models import Usuario, Perfil, Turno, Unidade
from .forms import UsuarioCreationForm, UsuarioChangeForm  # criaremos já já

@admin.register(Usuario)
class UsuarioAdmin(DjangoUserAdmin):
    add_form = UsuarioCreationForm
    form = UsuarioChangeForm
    model = Usuario

    list_display = ("id", "username", "nome", "matricula", "perfil", "unidade", "turno", "is_active", "is_staff")
    list_filter = ("perfil", "unidade", "turno", "is_active", "is_staff", "is_superuser")
    search_fields = ("username", "nome", "matricula")
    ordering = ("matricula",)

    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("Identificação", {"fields": ("nome", "matricula", "perfil", "unidade", "turno", "id_brk")}),
        ("Permissões", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Datas", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("username", "password1", "password2", "nome", "matricula", "perfil", "unidade", "turno",
                       "is_active", "is_staff", "is_superuser"),
        }),
    )

@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ("cod_perfil", "perfil")
    search_fields = ("cod_perfil", "perfil")

@admin.register(Turno)
class TurnoAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nome", "ativo")
    list_filter = ("ativo",)
    search_fields = ("codigo", "nome")

@admin.register(Unidade)
class UnidadeAdmin(admin.ModelAdmin):
    list_display = ("nome",)
    search_fields = ("nome",)