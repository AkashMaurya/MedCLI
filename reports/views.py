from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Report

@login_required
def report_list(request):
    reports = Report.objects.all()
    return render(request, 'reports/list.html', {'reports': reports})

@login_required
def analytics_dashboard(request):
    return render(request, 'reports/analytics.html')
