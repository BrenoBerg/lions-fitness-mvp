from decimal import Decimal
from django import forms
from .models import RegistroCarga


class RegistroCargaForm(forms.ModelForm):
    class Meta:
        model = RegistroCarga
        fields = ["carga_utilizada"]
        labels = {"carga_utilizada": "Carga utilizada (kg)"}
        help_texts = {
            "carga_utilizada": "Informe a carga total utilizada no exercício."
        }
        widgets = {
            "carga_utilizada": forms.NumberInput(
                attrs={
                    "min": "0.5",
                    "max": "500",
                    "step": "0.5",
                    "inputmode": "decimal",
                    "autocomplete": "off",
                    "aria-describedby": "carga-ajuda carga-erro",
                }
            )
        }

    def clean_carga_utilizada(self):
        carga = self.cleaned_data["carga_utilizada"]
        if carga > Decimal("500"):
            raise forms.ValidationError("Informe uma carga de até 500 kg.")
        return carga
