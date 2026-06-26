from django.test import TestCase
from loteria.forms import LoteriaForm
from loteria.models import NumeroLoteria
from datetime import date


class LoteriaFormValidoTest(TestCase):
    """
    Tests del formulario V2 — datos válidos y validación de campos.
    """

    def test_formulario_valido(self):
        datos = {'numero': '4521', 'fecha': '2025-06-15'}
        form = LoteriaForm(data=datos)
        self.assertTrue(form.is_valid())

    def test_numero_vacio(self):
        datos = {'numero': '', 'fecha': '2025-06-15'}
        form = LoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('numero', form.errors)

    def test_fecha_vacia(self):
        datos = {'numero': '4521', 'fecha': ''}
        form = LoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('fecha', form.errors)

    def test_ambos_campos_vacios(self):
        datos = {'numero': '', 'fecha': ''}
        form = LoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('numero', form.errors)
        self.assertIn('fecha', form.errors)

    def test_numero_cero(self):
        datos = {'numero': '0', 'fecha': '2025-06-15'}
        form = LoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('numero', form.errors)

    def test_numero_negativo(self):
        datos = {'numero': '-5', 'fecha': '2025-06-15'}
        form = LoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('numero', form.errors)

    def test_numero_minimo_valido(self):
        datos = {'numero': '1', 'fecha': '2025-06-15'}
        form = LoteriaForm(data=datos)
        self.assertTrue(form.is_valid())

    def test_fecha_formato_invalido(self):
        datos = {'numero': '4521', 'fecha': 'no-es-fecha'}
        form = LoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertIn('fecha', form.errors)

    def test_formulario_solo_tiene_dos_campos(self):
        form = LoteriaForm()
        self.assertEqual(list(form.fields.keys()), ['numero', 'fecha'])


class LoteriaFormDuplicadoCrearTest(TestCase):
    """
    Tests de validación de duplicados al CREAR (CU-LOT-001-V2).
    """

    def setUp(self):
        self.registro_existente = NumeroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15)
        )

    def test_duplicado_detectado_al_crear(self):
        datos = {'numero': '4521', 'fecha': '2025-06-15'}
        form = LoteriaForm(data=datos)
        self.assertFalse(form.is_valid())
        self.assertTrue(len(form.non_field_errors()) > 0)

    def test_sin_duplicado_diferente_fecha(self):
        datos = {'numero': '4521', 'fecha': '2025-07-20'}
        form = LoteriaForm(data=datos)
        self.assertTrue(form.is_valid())

    def test_sin_duplicado_diferente_numero(self):
        datos = {'numero': '9999', 'fecha': '2025-06-15'}
        form = LoteriaForm(data=datos)
        self.assertTrue(form.is_valid())


class LoteriaFormDuplicadoEditarTest(TestCase):
    """
    Tests de validación de duplicados al EDITAR (CU-LOT-002-V2).
    """

    def setUp(self):
        self.registro1 = NumeroLoteria.objects.create(
            numero=4521, fecha=date(2025, 6, 15)
        )
        self.registro2 = NumeroLoteria.objects.create(
            numero=9999, fecha=date(2025, 7, 20)
        )

    def test_editar_mismo_registro_no_es_duplicado(self):
        datos = {'numero': '4521', 'fecha': '2025-06-15'}
        form = LoteriaForm(data=datos, instance=self.registro1)
        self.assertTrue(form.is_valid())

    def test_editar_genera_duplicado_con_otro_registro(self):
        datos = {'numero': '4521', 'fecha': '2025-06-15'}
        form = LoteriaForm(data=datos, instance=self.registro2)
        self.assertFalse(form.is_valid())
        self.assertTrue(len(form.non_field_errors()) > 0)
