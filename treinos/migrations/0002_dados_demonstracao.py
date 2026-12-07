from decimal import Decimal
from django.db import migrations


def criar_dados(apps, schema_editor):
    Aluno = apps.get_model("treinos", "Aluno")
    FichaTreino = apps.get_model("treinos", "FichaTreino")
    Exercicio = apps.get_model("treinos", "Exercicio")
    ItemTreino = apps.get_model("treinos", "ItemTreino")

    aluno, _ = Aluno.objects.get_or_create(
        email="joao.exemplo@lionsfitness.local", defaults={"nome": "João Exemplo"}
    )
    ficha, _ = FichaTreino.objects.get_or_create(
        aluno=aluno,
        nome="Treino A — Membros Superiores",
        defaults={"objetivo": "Força e condicionamento", "ativa": True},
    )
    exercicio, _ = Exercicio.objects.get_or_create(
        nome="Supino reto",
        defaults={
            "grupo_muscular": "Peitoral",
            "orientacao": "Mantenha os pés apoiados e realize o movimento de forma controlada.",
        },
    )
    ItemTreino.objects.get_or_create(
        ficha=ficha,
        ordem=1,
        defaults={
            "exercicio": exercicio,
            "series": 3,
            "repeticoes": 12,
            "carga_recomendada": Decimal("20.0"),
        },
    )


def remover_dados(apps, schema_editor):
    Aluno = apps.get_model("treinos", "Aluno")
    Aluno.objects.filter(email="joao.exemplo@lionsfitness.local").delete()


class Migration(migrations.Migration):
    dependencies = [("treinos", "0001_initial")]
    operations = [migrations.RunPython(criar_dados, remover_dados)]
