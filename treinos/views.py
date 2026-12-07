from django.contrib import messages
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import RegistroCargaForm
from .models import FichaTreino, ItemTreino, RegistroCarga


def _ficha_demo():
    ficha = (
        FichaTreino.objects.filter(ativa=True)
        .select_related("aluno")
        .prefetch_related("itens__exercicio")
        .first()
    )
    if ficha is None:
        raise Http404("A ficha de demonstração ainda não foi cadastrada.")
    return ficha


def menu_inicial(request):
    return render(request, "treinos/menu_inicial.html", {"ficha": _ficha_demo()})


@require_http_methods(["GET", "POST"])
def ficha_treino(request):
    ficha = _ficha_demo()
    item = ficha.itens.first()
    if item is None:
        raise Http404("A ficha não possui exercícios cadastrados.")

    form = RegistroCargaForm(request.POST or None, initial={"carga_utilizada": 22})
    if request.method == "POST" and form.is_valid():
        registro = form.save(commit=False)
        registro.item_treino = item
        registro.save()
        messages.success(request, "Carga registrada com sucesso!")
        return redirect("treinos:confirmacao", pk=registro.pk)

    return render(
        request,
        "treinos/ficha_treino.html",
        {"ficha": ficha, "item": item, "form": form},
    )


def confirmacao_registro(request, pk):
    registro = get_object_or_404(
        RegistroCarga.objects.select_related(
            "item_treino__exercicio", "item_treino__ficha__aluno"
        ),
        pk=pk,
    )
    return render(
        request, "treinos/confirmacao_registro.html", {"registro": registro}
    )
