from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Patient
from accounts.models import User

@login_required
def patient_list(request):
    patients = Patient.objects.select_related('user').all()
    return render(request, 'patients/list.html', {'patients': patients})

@login_required
def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    return render(request, 'patients/detail.html', {'patient': patient})

@login_required
def patient_add(request):
    if request.method == 'POST':
        # Handle patient creation
        return redirect('patients:list')
    return render(request, 'patients/add.html')

@login_required
def patient_edit(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    return render(request, 'patients/edit.html', {'patient': patient})
