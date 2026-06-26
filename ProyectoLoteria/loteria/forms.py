from django import forms
from .models import NumeroLoteria


class LoteriaForm(forms.ModelForm):
    """
    Formulario V2 — Registro y Edición de Número de Lotería.
    Usado en CU-LOT-001-V2 (Registrar) y CU-LOT-002-V2 (Actualizar).

    Validaciones:
      - RN-001: Campos obligatorios (Django lo hace por defecto).
      - RN-002: El número debe ser positivo (> 0).
      - RN-003: No se permiten duplicados (mismo número + misma fecha).
               Al editar, se excluye el registro actual (DS-002-V2: exclude(id=id)).
    """

    class Meta:
        model = NumeroLoteria
        fields = ['numero', 'fecha']

        widgets = {
            'numero': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ej: 4521',
                'min': '1',
                'id': 'id_numero',
            }),
            'fecha': forms.DateInput(attrs={
                'class': 'form-input',
                'type': 'date',
                'id': 'id_fecha',
            }),
        }

    def clean_numero(self):
        """RN-002: El número debe ser positivo (mayor a cero)."""
        numero = self.cleaned_data.get('numero')
        if numero is not None and numero <= 0:
            raise forms.ValidationError("El número debe ser mayor a cero.")
        return numero

    def clean(self):
        """
        RN-003 / FA-2: Verificar duplicados (mismo número en la misma fecha).
        DS-001-V2: filter(numero=numero, fecha=fecha)
        DS-002-V2: filter(numero=numero, fecha=fecha).exclude(id=id)
        """
        cleaned_data = super().clean()
        numero = cleaned_data.get('numero')
        fecha = cleaned_data.get('fecha')

        if numero and fecha:
            qs = NumeroLoteria.objects.filter(numero=numero, fecha=fecha)
            # Si estamos editando, excluir el registro actual
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise forms.ValidationError(
                    "Este número ya existe para esa fecha."
                )

        return cleaned_data
