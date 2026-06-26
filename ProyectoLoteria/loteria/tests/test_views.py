from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from loteria.models import NumeroLoteria
from datetime import date


# =============================================================================
# CU-LOT-001-V2: Registrar Número de Lotería — Tests de Vista
# =============================================================================

class RegistrarNumeroViewTest(TestCase):
    """Tests para la vista registrar_numero — CU-LOT-001-V2."""

    def setUp(self):
        self.usuario = User.objects.create_user('admin', password='admin123')
        self.client.login(username='admin', password='admin123')

    def test_get_muestra_formulario(self):
        respuesta = self.client.get(reverse('loteria:registrar'))
        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, 'loteria/registro.html')
        self.assertIn('form', respuesta.context)

    def test_post_valido_crea_registro(self):
        self.client.post(reverse('loteria:registrar'), {
            'numero': '4521',
            'fecha': '2025-06-15'
        })
        self.assertEqual(NumeroLoteria.objects.count(), 1)
        self.assertEqual(NumeroLoteria.objects.first().numero, 4521)

    def test_post_valido_redirige_a_listado(self):
        respuesta = self.client.post(reverse('loteria:registrar'), {
            'numero': '4521',
            'fecha': '2025-06-15'
        })
        self.assertRedirects(respuesta, reverse('loteria:listado'))

    def test_post_valido_muestra_mensaje_exito(self):
        respuesta = self.client.post(reverse('loteria:registrar'), {
            'numero': '4521',
            'fecha': '2025-06-15'
        }, follow=True)
        self.assertContains(respuesta, "Número registrado correctamente.")

    def test_post_invalido_no_crea_registro(self):
        self.client.post(reverse('loteria:registrar'), {
            'numero': '',
            'fecha': ''
        })
        self.assertEqual(NumeroLoteria.objects.count(), 0)

    def test_post_invalido_muestra_formulario_con_errores(self):
        respuesta = self.client.post(reverse('loteria:registrar'), {
            'numero': '',
            'fecha': ''
        })
        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, 'loteria/registro.html')
        form = respuesta.context['form']
        self.assertFalse(form.is_valid())

    def test_post_duplicado_no_crea_registro(self):
        NumeroLoteria.objects.create(numero=4521, fecha=date(2025, 6, 15))
        self.client.post(reverse('loteria:registrar'), {
            'numero': '4521',
            'fecha': '2025-06-15'
        })
        self.assertEqual(NumeroLoteria.objects.count(), 1)

    def test_requiere_login(self):
        self.client.logout()
        respuesta = self.client.get(reverse('loteria:registrar'))
        self.assertEqual(respuesta.status_code, 302)


# =============================================================================
# CU-LOT-002-V2: Actualizar Número de Lotería — Tests de Vista
# =============================================================================

class ActualizarNumeroViewTest(TestCase):
    """Tests para la vista actualizar_numero — CU-LOT-002-V2."""

    def setUp(self):
        self.usuario = User.objects.create_user('admin', password='admin123')
        self.client.login(username='admin', password='admin123')
        self.registro = NumeroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15)
        )

    def test_get_muestra_formulario_con_datos(self):
        respuesta = self.client.get(
            reverse('loteria:actualizar', args=[self.registro.pk])
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, 'loteria/editar.html')
        self.assertContains(respuesta, "4521")

    def test_post_valido_actualiza_registro(self):
        self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '9999', 'fecha': '2025-12-25'}
        )
        self.registro.refresh_from_db()
        self.assertEqual(self.registro.numero, 9999)
        self.assertEqual(self.registro.fecha, date(2025, 12, 25))

    def test_post_valido_redirige(self):
        respuesta = self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '9999', 'fecha': '2025-12-25'}
        )
        self.assertRedirects(respuesta, reverse('loteria:listado'))

    def test_post_valido_muestra_mensaje(self):
        respuesta = self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '9999', 'fecha': '2025-12-25'},
            follow=True
        )
        self.assertContains(respuesta, "Número actualizado correctamente.")

    def test_post_duplicado_no_actualiza(self):
        NumeroLoteria.objects.create(numero=7777, fecha=date(2025, 7, 20))
        self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '7777', 'fecha': '2025-07-20'}
        )
        self.registro.refresh_from_db()
        self.assertEqual(self.registro.numero, 4521)

    def test_editar_sin_cambiar_datos(self):
        respuesta = self.client.post(
            reverse('loteria:actualizar', args=[self.registro.pk]),
            {'numero': '4521', 'fecha': '2025-06-15'}
        )
        self.assertRedirects(respuesta, reverse('loteria:listado'))

    def test_registro_inexistente_redirige(self):
        respuesta = self.client.get(
            reverse('loteria:actualizar', args=[9999])
        )
        self.assertEqual(respuesta.status_code, 302)

    def test_requiere_login(self):
        self.client.logout()
        respuesta = self.client.get(
            reverse('loteria:actualizar', args=[self.registro.pk])
        )
        self.assertEqual(respuesta.status_code, 302)


# =============================================================================
# CU-LOT-003-V2: Borrar Número de Lotería — Tests de Vista
# =============================================================================

class BorrarNumeroViewTest(TestCase):
    """Tests para la vista borrar_numero — CU-LOT-003-V2."""

    def setUp(self):
        self.usuario = User.objects.create_user('admin', password='admin123')
        self.client.login(username='admin', password='admin123')
        self.registro = NumeroLoteria.objects.create(
            numero=4521,
            fecha=date(2025, 6, 15)
        )

    def test_get_muestra_confirmacion(self):
        respuesta = self.client.get(
            reverse('loteria:borrar', args=[self.registro.pk])
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, 'loteria/confirmar_borrar.html')
        self.assertEqual(NumeroLoteria.objects.count(), 1)

    def test_get_muestra_datos_del_registro(self):
        respuesta = self.client.get(
            reverse('loteria:borrar', args=[self.registro.pk])
        )
        self.assertContains(respuesta, "4521")

    def test_post_elimina_registro(self):
        self.client.post(
            reverse('loteria:borrar', args=[self.registro.pk])
        )
        self.assertEqual(NumeroLoteria.objects.count(), 0)

    def test_eliminacion_es_permanente(self):
        pk = self.registro.pk
        self.client.post(reverse('loteria:borrar', args=[pk]))
        self.assertFalse(NumeroLoteria.objects.filter(pk=pk).exists())

    def test_post_redirige_a_listado(self):
        respuesta = self.client.post(
            reverse('loteria:borrar', args=[self.registro.pk])
        )
        self.assertRedirects(respuesta, reverse('loteria:listado'))

    def test_post_muestra_mensaje_exito(self):
        respuesta = self.client.post(
            reverse('loteria:borrar', args=[self.registro.pk]),
            follow=True
        )
        self.assertContains(respuesta, "Número eliminado correctamente.")

    def test_registro_inexistente_redirige(self):
        respuesta = self.client.get(
            reverse('loteria:borrar', args=[9999])
        )
        self.assertEqual(respuesta.status_code, 302)

    def test_requiere_login(self):
        self.client.logout()
        respuesta = self.client.get(
            reverse('loteria:borrar', args=[self.registro.pk])
        )
        self.assertEqual(respuesta.status_code, 302)


# =============================================================================
# CU-LOT-004-V2: Listar Números de Lotería — Tests de Vista
# =============================================================================

class ListarNumerosViewTest(TestCase):
    """Tests para la vista listar_numeros — CU-LOT-004-V2."""

    def setUp(self):
        self.usuario = User.objects.create_user('admin', password='admin123')
        self.client.login(username='admin', password='admin123')
        self.reg1 = NumeroLoteria.objects.create(
            numero=4521, fecha=date(2025, 6, 15)
        )
        self.reg2 = NumeroLoteria.objects.create(
            numero=7777, fecha=date(2025, 7, 20)
        )

    def test_vista_responde_ok(self):
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertEqual(respuesta.status_code, 200)

    def test_vista_usa_template_correcto(self):
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertTemplateUsed(respuesta, 'loteria/listado.html')

    def test_vista_muestra_registros(self):
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertContains(respuesta, "4521")
        self.assertContains(respuesta, "7777")

    def test_contexto_contiene_registros(self):
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertIn('registros', respuesta.context)
        self.assertEqual(respuesta.context['registros'].count(), 2)

    def test_lista_vacia(self):
        NumeroLoteria.objects.all().delete()
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "No hay números registrados")

    def test_ordenado_por_fecha_descendente(self):
        respuesta = self.client.get(reverse('loteria:listado'))
        registros = list(respuesta.context['registros'])
        self.assertEqual(registros[0].numero, 7777)
        self.assertEqual(registros[1].numero, 4521)

    def test_cada_fila_tiene_boton_editar(self):
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertContains(respuesta, "Editar")
        self.assertContains(
            respuesta,
            reverse('loteria:actualizar', args=[self.reg1.pk])
        )
        self.assertContains(
            respuesta,
            reverse('loteria:actualizar', args=[self.reg2.pk])
        )

    def test_cada_fila_tiene_boton_eliminar(self):
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertContains(respuesta, "Eliminar")
        self.assertContains(
            respuesta,
            reverse('loteria:borrar', args=[self.reg1.pk])
        )
        self.assertContains(
            respuesta,
            reverse('loteria:borrar', args=[self.reg2.pk])
        )

    def test_requiere_login(self):
        self.client.logout()
        respuesta = self.client.get(reverse('loteria:listado'))
        self.assertEqual(respuesta.status_code, 302)
