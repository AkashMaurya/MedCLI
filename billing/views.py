from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Bill

@login_required
def bill_list(request):
    bills = Bill.objects.select_related('patient__user').all()
    return render(request, 'billing/list.html', {'bills': bills})

@login_required
def bill_add(request):
    return render(request, 'billing/add.html')

@login_required
def bill_detail(request, pk):
    bill = get_object_or_404(Bill, pk=pk)
    return render(request, 'billing/detail.html', {'bill': bill})
