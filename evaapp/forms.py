from django import forms
from .models import Paciente, Medicamento, Prescripcion

class PacienteForm(forms.ModelForm):
    class Meta:
        model = Paciente
        fields = ['nombre', 'rut', 'fecha_nacimiento', 'direccion', 'telefono', 'antecedentes_medicos']

class MedicamentoForm(forms.ModelForm):
    class Meta:
        model = Medicamento
        fields = ['nombre', 'descripcion', 'concentracion', 'laboratorio', 'via_administracion']

class PrescripcionForm(forms.ModelForm):
    fecha_inicio = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    class Meta:
        model = Prescripcion
        fields = ['paciente', 'medicamento', 'dosis', 'frecuencia', 'duracion_dias', 'fecha_inicio', 'indicaciones']
