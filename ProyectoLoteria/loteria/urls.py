from django.urls import path
from . import views

app_name = 'loteria'

urlpatterns = [
    # CU-LOT-004-V2: Listar
    # DS-004-V2: GET /loteria/
    path('', views.listar_numeros, name='listado'),

    # CU-LOT-001-V2: Registrar
    # DS-001-V2: GET/POST /loteria/nuevo/
    path('nuevo/', views.registrar_numero, name='registrar'),

    # CU-LOT-002-V2: Actualizar
    # DS-002-V2: GET/POST /loteria/{id}/editar/
    path('<int:pk>/editar/', views.actualizar_numero, name='actualizar'),

    # CU-LOT-003-V2: Borrar
    # DS-003-V2: GET/POST /loteria/{id}/borrar/
    path('<int:pk>/borrar/', views.borrar_numero, name='borrar'),
]
