from django.urls import path
from . import views

app_name = "treinos"
urlpatterns = [
    path("", views.menu_inicial, name="menu_inicial"),
    path("treino/", views.ficha_treino, name="ficha_treino"),
    path(
        "registro/<int:pk>/confirmacao/",
        views.confirmacao_registro,
        name="confirmacao",
    ),
]
