from django.urls import reverse, resolve
from django.test import TestCase
from loteria import views


class URLsLoteriaTest(TestCase):
    """
    Tests de URLs V2 — Verificación de rutas y resolución a vistas.
    """

    # ---- CU-LOT-001-V2: Registrar ----

    def test_url_registrar_es_correcta(self):
        url = reverse('loteria:registrar')
        self.assertEqual(url, '/loteria/nuevo/')

    def test_url_registrar_resuelve_vista_correcta(self):
        resolucion = resolve('/loteria/nuevo/')
        self.assertEqual(resolucion.func, views.registrar_numero)

    # ---- CU-LOT-004-V2: Listar ----

    def test_url_listado_es_correcta(self):
        url = reverse('loteria:listado')
        self.assertEqual(url, '/loteria/')

    def test_url_listado_resuelve_vista_correcta(self):
        resolucion = resolve('/loteria/')
        self.assertEqual(resolucion.func, views.listar_numeros)

    # ---- CU-LOT-002-V2: Actualizar ----

    def test_url_actualizar_con_pk(self):
        url = reverse('loteria:actualizar', args=[1])
        self.assertEqual(url, '/loteria/1/editar/')

    def test_url_actualizar_resuelve_vista_correcta(self):
        resolucion = resolve('/loteria/1/editar/')
        self.assertEqual(resolucion.func, views.actualizar_numero)

    # ---- CU-LOT-003-V2: Borrar ----

    def test_url_borrar_con_pk(self):
        url = reverse('loteria:borrar', args=[1])
        self.assertEqual(url, '/loteria/1/borrar/')

    def test_url_borrar_resuelve_vista_correcta(self):
        resolucion = resolve('/loteria/1/borrar/')
        self.assertEqual(resolucion.func, views.borrar_numero)

    def test_app_name_es_loteria(self):
        url = reverse('loteria:registrar')
        self.assertTrue(url.startswith('/loteria/'))
