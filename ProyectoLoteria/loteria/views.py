from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.http import Http404

from .forms import LoteriaForm
from .models import NumeroLoteria


# =============================================================================
# CU-LOT-004-V2: Listar Números de Lotería
# =============================================================================

@login_required
def listar_numeros(request):
    """
    DS-004-V2: GET /loteria/
    Consulta todos los registros ordenados por fecha descendente.
    FA-1: Si no hay registros, muestra mensaje vacío con enlace a registrar.
    """
    registros = NumeroLoteria.objects.all().order_by('-fecha')
    return render(request, 'loteria/listado.html', {'registros': registros})


# =============================================================================
# CU-LOT-001-V2: Registrar Número de Lotería
# =============================================================================

@login_required
def registrar_numero(request):
    """
    DS-001-V2:
    GET  /loteria/nuevo/ → formulario vacío
    POST /loteria/nuevo/ → valida → verifica duplicado → guarda → redirige

    FA-1: Datos inválidos → renderiza formulario con errores.
    FA-2: Número duplicado → aviso en formulario.
    """
    if request.method == 'POST':
        form = LoteriaForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Número registrado correctamente.")
                return redirect('loteria:listado')
            except IntegrityError:
                messages.error(
                    request,
                    "Error al guardar. Verifique que no exista un duplicado."
                )
    else:
        form = LoteriaForm()

    return render(request, 'loteria/registro.html', {'form': form})


# =============================================================================
# CU-LOT-002-V2: Actualizar Número de Lotería
# =============================================================================

@login_required
def actualizar_numero(request, pk):
    """
    DS-002-V2:
    GET  /loteria/{id}/editar/ → busca registro → formulario con datos actuales
    POST /loteria/{id}/editar/ → valida → verifica duplicado (exclude id) → actualiza → redirige

    FA-1: Datos inválidos → errores en formulario.
    FA-2: Duplicado → aviso en formulario.
    FA-3: Registro no existe → redirige al listado con error.
    """
    try:
        registro = get_object_or_404(NumeroLoteria, pk=pk)
    except Http404:
        messages.error(request, "El registro no existe.")
        return redirect('loteria:listado')

    if request.method == 'POST':
        form = LoteriaForm(request.POST, instance=registro)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Número actualizado correctamente.")
                return redirect('loteria:listado')
            except IntegrityError:
                messages.error(request, "Error al actualizar el registro.")
    else:
        form = LoteriaForm(instance=registro)

    return render(request, 'loteria/editar.html', {
        'form': form,
        'registro': registro,
    })


# =============================================================================
# CU-LOT-003-V2: Borrar Número de Lotería
# =============================================================================

@login_required
def borrar_numero(request, pk):
    """
    DS-003-V2:
    GET  /loteria/{id}/borrar/ → busca registro → pantalla de confirmación
    POST /loteria/{id}/borrar/ → elimina → redirige al listado

    FA-1: Administrador cancela → regresa al listado sin cambios.
    FA-2: Registro no existe → redirige al listado con error.
    RN-001: Se debe pedir confirmación antes de eliminar.
    RN-002: La eliminación es permanente.
    """
    try:
        registro = get_object_or_404(NumeroLoteria, pk=pk)
    except Http404:
        messages.error(request, "El registro no existe.")
        return redirect('loteria:listado')

    if request.method == 'POST':
        try:
            registro.delete()
            messages.success(request, "Número eliminado correctamente.")
            return redirect('loteria:listado')
        except Exception:
            messages.error(request, "Error al eliminar el registro.")
            return redirect('loteria:listado')

    return render(request, 'loteria/confirmar_borrar.html', {
        'registro': registro,
    })
