from django.core.validators import MinValueValidator
from django.db import models


class Aluno(models.Model):
    nome = models.CharField(max_length=120)
    email = models.EmailField(unique=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class FichaTreino(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE, related_name="fichas")
    nome = models.CharField(max_length=120)
    objetivo = models.CharField(max_length=180, blank=True)
    ativa = models.BooleanField(default=True)

    class Meta:
        ordering = ["-ativa", "nome"]

    def __str__(self):
        return f"{self.nome} — {self.aluno}"


class Exercicio(models.Model):
    nome = models.CharField(max_length=120)
    grupo_muscular = models.CharField(max_length=100)
    orientacao = models.TextField(blank=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class ItemTreino(models.Model):
    ficha = models.ForeignKey(
        FichaTreino, on_delete=models.CASCADE, related_name="itens"
    )
    exercicio = models.ForeignKey(
        Exercicio, on_delete=models.PROTECT, related_name="itens_treino"
    )
    series = models.PositiveSmallIntegerField(default=3)
    repeticoes = models.PositiveSmallIntegerField(default=12)
    carga_recomendada = models.DecimalField(
        max_digits=6,
        decimal_places=1,
        validators=[MinValueValidator(0)],
        help_text="Carga em quilogramas.",
    )
    ordem = models.PositiveSmallIntegerField(default=1)

    class Meta:
        ordering = ["ordem", "id"]
        constraints = [
            models.UniqueConstraint(
                fields=["ficha", "ordem"], name="item_unico_por_ordem"
            )
        ]

    def __str__(self):
        return f"{self.exercicio} ({self.ficha.nome})"


class RegistroCarga(models.Model):
    item_treino = models.ForeignKey(
        ItemTreino, on_delete=models.CASCADE, related_name="registros"
    )
    carga_utilizada = models.DecimalField(
        max_digits=6,
        decimal_places=1,
        validators=[MinValueValidator(0.5)],
        help_text="Carga em quilogramas.",
    )
    registrado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-registrado_em"]

    def __str__(self):
        return f"{self.item_treino.exercicio}: {self.carga_utilizada} kg"
