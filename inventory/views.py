from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Medicine

@login_required
def medicine_list(request):
    medicines = Medicine.objects.all()
    return render(request, 'inventory/list.html', {'medicines': medicines})

@login_required
def medicine_add(request):
    return render(request, 'inventory/add.html')

@login_required
def medicine_detail(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    return render(request, 'inventory/detail.html', {'medicine': medicine})

@login_required
def medicine_alerts(request):
    low_stock = Medicine.objects.filter(quantity__lte=20)
    return render(request, 'inventory/alerts.html', {'medicines': low_stock})
