from django.contrib import admin
from .models import Aluno, Exercicio, FichaTreino, ItemTreino, RegistroCarga


class ItemTreinoInline(admin.TabularInline):
    model = ItemTreino
    extra = 0


@admin.register(FichaTreino)
class FichaTreinoAdmin(admin.ModelAdmin):
    list_display = ("nome", "aluno", "ativa")
    list_filter = ("ativa",)
    inlines = (ItemTreinoInline,)


@admin.register(RegistroCarga)
class RegistroCargaAdmin(admin.ModelAdmin):
    list_display = ("item_treino", "carga_utilizada", "registrado_em")
    list_filter = ("registrado_em",)


admin.site.register(Aluno)
admin.site.register(Exercicio)
