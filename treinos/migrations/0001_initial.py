import django.core.validators
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Aluno',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=120)),
                ('email', models.EmailField(max_length=254, unique=True)),
            ],
            options={
                'ordering': ['nome'],
            },
        ),
        migrations.CreateModel(
            name='Exercicio',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=120)),
                ('grupo_muscular', models.CharField(max_length=100)),
                ('orientacao', models.TextField(blank=True)),
            ],
            options={
                'ordering': ['nome'],
            },
        ),
        migrations.CreateModel(
            name='FichaTreino',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=120)),
                ('objetivo', models.CharField(blank=True, max_length=180)),
                ('ativa', models.BooleanField(default=True)),
                ('aluno', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='fichas', to='treinos.aluno')),
            ],
            options={
                'ordering': ['-ativa', 'nome'],
            },
        ),
        migrations.CreateModel(
            name='ItemTreino',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('series', models.PositiveSmallIntegerField(default=3)),
                ('repeticoes', models.PositiveSmallIntegerField(default=12)),
                ('carga_recomendada', models.DecimalField(decimal_places=1, help_text='Carga em quilogramas.', max_digits=6, validators=[django.core.validators.MinValueValidator(0)])),
                ('ordem', models.PositiveSmallIntegerField(default=1)),
                ('exercicio', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='itens_treino', to='treinos.exercicio')),
                ('ficha', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='itens', to='treinos.fichatreino')),
            ],
            options={
                'ordering': ['ordem', 'id'],
            },
        ),
        migrations.CreateModel(
            name='RegistroCarga',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('carga_utilizada', models.DecimalField(decimal_places=1, help_text='Carga em quilogramas.', max_digits=6, validators=[django.core.validators.MinValueValidator(0.5)])),
                ('registrado_em', models.DateTimeField(auto_now_add=True)),
                ('item_treino', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='registros', to='treinos.itemtreino')),
            ],
            options={
                'ordering': ['-registrado_em'],
            },
        ),
        migrations.AddConstraint(
            model_name='itemtreino',
            constraint=models.UniqueConstraint(fields=('ficha', 'ordem'), name='item_unico_por_ordem'),
        ),
    ]
