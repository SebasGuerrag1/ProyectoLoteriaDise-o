from django.db import models


class NumeroLoteria(models.Model):
    """
    Modelo V2 — Número de Lotería.
    Representa un número de sorteo registrado en el sistema.

    Campos (CU-LOT-001-V2 / CU-LOT-002-V2):
      - numero: Número de lotería (entero positivo > 0)
      - fecha:  Fecha del sorteo

    Reglas de negocio:
      - RN-001: El número y la fecha son obligatorios.
      - RN-002: El número debe ser positivo.
      - RN-003: No se permiten duplicados del mismo número en la misma fecha.
    """

    numero = models.PositiveIntegerField(
        verbose_name="Número de Lotería",
        help_text="Ingrese un número entero positivo."
    )

    fecha = models.DateField(
        verbose_name="Fecha del Sorteo",
        help_text="Seleccione la fecha del sorteo."
    )

    class Meta:
        # RN-003: No se permite registrar el mismo número para la misma fecha
        constraints = [
            models.UniqueConstraint(
                fields=['numero', 'fecha'],
                name='unique_numero_fecha_v2',
                violation_error_message="Ya existe un registro con este número para la misma fecha."
            )
        ]
        verbose_name = "Número de Lotería"
        verbose_name_plural = "Números de Lotería"
        # RN-001 CU-LOT-004-V2: La lista se ordena por fecha de más reciente a más antigua.
        ordering = ['-fecha']

    def __str__(self):
        return f"#{self.numero} — {self.fecha}"
