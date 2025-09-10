
from django.urls import path
from . import views
app_name = 'evaapp'

urlpatterns = [
    # path('', views.home, name='home'),
    path('pacientes/', views.paciente_list, name='paciente_list'),
    path('pacientes/nuevo/', views.paciente_create, name='paciente_create'),
    path('pacientes/<int:pk>/editar/', views.paciente_update, name='paciente_update'),
    path('pacientes/<int:pk>/eliminar/', views.paciente_delete, name='paciente_delete'),

    path('medicamentos/', views.medicamento_list, name='medicamento_list'),
    path('medicamentos/nuevo/', views.medicamento_create, name='medicamento_create'),
    path('medicamentos/<int:pk>/editar/', views.medicamento_update, name='medicamento_update'),
    path('medicamentos/<int:pk>/eliminar/', views.medicamento_delete, name='medicamento_delete'),

    path('', views.prescripcion_list, name='prescripcion_list'),
    path('prescripciones/nuevo/', views.prescripcion_create, name='prescripcion_create'),
    path('prescripciones/<int:pk>/editar/', views.prescripcion_update, name='prescripcion_update'),
    path('prescripciones/<int:pk>/eliminar/', views.prescripcion_delete, name='prescripcion_delete'),
]
