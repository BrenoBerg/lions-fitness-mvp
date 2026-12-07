from decimal import Decimal
from django.test import TestCase
from django.urls import reverse

from .models import FichaTreino, RegistroCarga


class FluxoMVPTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.ficha = FichaTreino.objects.select_related("aluno").get(ativa=True)

    def test_menu_inicial_exibe_aluno_e_ficha(self):
        resposta = self.client.get(reverse("treinos:menu_inicial"))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "João Exemplo")
        self.assertContains(resposta, "Acessar minha ficha")

    def test_ficha_exibe_exercicio_e_valores_planejados(self):
        resposta = self.client.get(reverse("treinos:ficha_treino"))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Supino reto")
        self.assertContains(resposta, "20 kg")
        self.assertContains(resposta, "Registrar carga")

    def test_registro_valido_e_redirecionado_para_confirmacao(self):
        resposta = self.client.post(
            reverse("treinos:ficha_treino"), {"carga_utilizada": "22"}
        )
        registro = RegistroCarga.objects.get()
        self.assertEqual(registro.carga_utilizada, Decimal("22"))
        self.assertRedirects(
            resposta, reverse("treinos:confirmacao", kwargs={"pk": registro.pk})
        )

    def test_confirmacao_exibe_detalhes_do_registro(self):
        item = self.ficha.itens.first()
        registro = RegistroCarga.objects.create(
            item_treino=item, carga_utilizada=Decimal("22")
        )
        resposta = self.client.get(
            reverse("treinos:confirmacao", kwargs={"pk": registro.pk})
        )
        self.assertContains(resposta, "Carga registrada com sucesso!")
        self.assertContains(resposta, "22 kg")
        self.assertContains(resposta, "Voltar ao treino")
        self.assertContains(resposta, "Retornar ao menu")

    def test_carga_acima_do_limite_nao_e_registrada(self):
        resposta = self.client.post(
            reverse("treinos:ficha_treino"), {"carga_utilizada": "501"}
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Informe uma carga de até 500 kg.")
        self.assertFalse(RegistroCarga.objects.exists())

    def test_carga_zero_nao_e_registrada(self):
        resposta = self.client.post(
            reverse("treinos:ficha_treino"), {"carga_utilizada": "0"}
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "maior ou igual a 0.5")
        self.assertFalse(RegistroCarga.objects.exists())

    def test_registro_inexistente_retorna_404(self):
        resposta = self.client.get(
            reverse("treinos:confirmacao", kwargs={"pk": 99999})
        )
        self.assertEqual(resposta.status_code, 404)
