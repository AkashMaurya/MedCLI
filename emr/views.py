from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import MedicalRecord

@login_required
def record_list(request):
    records = MedicalRecord.objects.select_related('patient__user', 'doctor').all()
    return render(request, 'emr/list.html', {'records': records})

@login_required
def record_add(request):
    return render(request, 'emr/add.html')

@login_required
def record_detail(request, pk):
    record = get_object_or_404(MedicalRecord, pk=pk)
    return render(request, 'emr/detail.html', {'record': record})
