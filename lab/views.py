from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import LabOrder, LabTest

@login_required
def lab_order_list(request):
    orders = LabOrder.objects.select_related('patient__user', 'test').all()
    return render(request, 'lab/list.html', {'orders': orders})

@login_required
def lab_test_list(request):
    tests = LabTest.objects.all()
    return render(request, 'lab/tests.html', {'tests': tests})

@login_required
def lab_order_add(request):
    return render(request, 'lab/add.html')

@login_required
def lab_order_detail(request, pk):
    order = get_object_or_404(LabOrder, pk=pk)
    return render(request, 'lab/detail.html', {'order': order})
