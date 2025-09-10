from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Paciente, Medicamento, Prescripcion
from .forms import PacienteForm, MedicamentoForm, PrescripcionForm
from django.http import HttpResponse

def home(request):
    return HttpResponse("hola :)")

@login_required
def paciente_list(request):
    pacientes = Paciente.objects.all()
    return render(request, 'evaapp/paciente_list.html', {'pacientes': pacientes})

@login_required
def paciente_create(request):
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('evaapp:paciente_list')
    else:
        form = PacienteForm()
    return render(request, 'evaapp/paciente_form.html', {'form': form, 'title': 'crear Paciente'})

@login_required
def paciente_update(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    if request.method == 'POST':
        form = PacienteForm(request.POST, instance=paciente)
        if form.is_valid():
            form.save()
            return redirect('evaapp:paciente_list')
    else:
        form = PacienteForm(instance=paciente)
    return render(request, 'evaapp/paciente_form.html', {'form': form, 'title': 'editar Paciente'})

@login_required
def paciente_delete(request, pk):
    paciente = get_object_or_404(Paciente, pk=pk)
    if request.method == 'POST':
        paciente.delete()
        return redirect('evaapp:paciente_list')
    return render(request, 'evaapp/paciente_confirm_delete.html', {'object': paciente})

@login_required
def medicamento_list(request):
    medicamentos = Medicamento.objects.all()
    return render(request, 'evaapp/medicamento_list.html', {'medicamentos': medicamentos})

@login_required
def medicamento_create(request):
    if request.method == 'POST':
        form = MedicamentoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('evaapp:medicamento_list')
    else:
        form = MedicamentoForm()
    return render(request, 'evaapp/medicamento_form.html', {'form': form, 'title': 'crear medicamento'})

@login_required
def medicamento_update(request, pk):
    medicamento = get_object_or_404(Medicamento, pk=pk)
    if request.method == 'POST':
        form = MedicamentoForm(request.POST, instance=medicamento)
        if form.is_valid():
            form.save()
            return redirect('evaapp:medicamento_list')
    else:
        form = MedicamentoForm(instance=medicamento)
    return render(request, 'evaapp/medicamento_form.html', {'form': form, 'title': 'editar medicamento'})

@login_required
def medicamento_delete(request, pk):
    medicamento = get_object_or_404(Medicamento, pk=pk)
    if request.method == 'POST':
        medicamento.delete()
        return redirect('evaapp:medicamento_list')
    return render(request, 'evaapp/medicamento_confirm_delete.html', {'object': medicamento})

@login_required
def prescripcion_list(request):
    prescripciones = Prescripcion.objects.select_related('paciente','medicamento').all()
    return render(request, 'evaapp/prescripcion_list.html', {'prescripciones': prescripciones})

@login_required
def prescripcion_create(request):
    if request.method == 'POST':
        form = PrescripcionForm(request.POST)
        if form.is_valid():
            presc = form.save(commit=False)
            presc.creado_por = request.user
            presc.save()
            return redirect('evaapp:prescripcion_list')
    else:
        form = PrescripcionForm()
    return render(request, 'evaapp/prescripcion_form.html', {'form': form, 'title': 'crear prescripción'})

@login_required
def prescripcion_update(request, pk):
    presc = get_object_or_404(Prescripcion, pk=pk)
    if request.method == 'POST':
        form = PrescripcionForm(request.POST, instance=presc)
        if form.is_valid():
            form.save()
            return redirect('evaapp:prescripcion_list')
    else:
        form = PrescripcionForm(instance=presc)
    return render(request, 'evaapp/prescripcion_form.html', {'form': form, 'title': 'editar prescripción'})

@login_required
def prescripcion_delete(request, pk):
    presc = get_object_or_404(Prescripcion, pk=pk)
    if request.method == 'POST':
        presc.delete()
        return redirect('evaapp:prescripcion_list')
    return render(request, 'evaapp/prescripcion_confirm_delete.html', {'object': presc})
