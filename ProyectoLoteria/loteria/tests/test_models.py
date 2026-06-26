from django.test import TestCase
from loteria.models import NumeroLoteria
from datetime import date


class NumeroLoteriaCreacionTest(TestCase):
    """
    Tests del modelo NumeroLoteria V2.
    """

    def test_crear_registro(self):
        """Crear registro con datos válidos."""
        registro = NumeroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15)
        )
        self.assertEqual(registro.numero, 4521)
        self.assertEqual(registro.fecha, date(2025, 6, 15))

    def test_str_retorna_formato_correcto(self):
        """El método __str__ retorna '#X — YYYY-MM-DD'."""
        registro = NumeroLoteria(numero=7777, fecha=date(2025, 12, 31))
        self.assertEqual(str(registro), "#7777 — 2025-12-31")


class NumeroLoteriaSetUpTest(TestCase):
    """
    Tests usando setUp para verificar persistencia.
    """

    def setUp(self):
        self.registro = NumeroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15)
        )

    def test_numero_correcto(self):
        self.assertEqual(self.registro.numero, 4521)

    def test_fecha_correcta(self):
        self.assertEqual(self.registro.fecha, date(2025, 6, 15))

    def test_actualizar_numero(self):
        self.registro.numero = 9999
        self.registro.save()
        registro_actualizado = NumeroLoteria.objects.get(pk=self.registro.pk)
        self.assertEqual(registro_actualizado.numero, 9999)

    def test_actualizar_fecha(self):
        self.registro.fecha = date(2025, 12, 25)
        self.registro.save()
        self.assertEqual(
            NumeroLoteria.objects.get(pk=self.registro.pk).fecha,
            date(2025, 12, 25)
        )

    def test_persistencia_en_base_de_datos(self):
        self.assertEqual(NumeroLoteria.objects.count(), 1)
        self.assertEqual(NumeroLoteria.objects.first().numero, 4521)


class NumeroLoteriaConstraintsTest(TestCase):
    """
    Tests para UniqueConstraint y metadatos del modelo V2.
    """

    def setUp(self):
        self.registro = NumeroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15)
        )

    def test_duplicado_mismo_numero_misma_fecha_falla(self):
        """No se puede registrar el mismo número para la misma fecha."""
        from django.db import IntegrityError
        with self.assertRaises(IntegrityError):
            NumeroLoteria.objects.create(
                numero=4521,
                fecha=date(2025, 6, 15)
            )

    def test_mismo_numero_diferente_fecha_ok(self):
        registro2 = NumeroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 7, 20)
        )
        self.assertEqual(NumeroLoteria.objects.count(), 2)
        self.assertEqual(registro2.numero, 4521)

    def test_diferente_numero_misma_fecha_ok(self):
        registro2 = NumeroLoteria.objects.create(
            numero=9999,
            fecha=date(2025, 6, 15)
        )
        self.assertEqual(NumeroLoteria.objects.count(), 2)
        self.assertEqual(registro2.numero, 9999)

    def test_verbose_name(self):
        self.assertEqual(NumeroLoteria._meta.verbose_name, "Número de Lotería")
        self.assertEqual(NumeroLoteria._meta.verbose_name_plural, "Números de Lotería")
