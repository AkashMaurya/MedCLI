from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Bed, Room

@login_required
def bed_list(request):
    beds = Bed.objects.select_related('room').all()
    rooms = Room.objects.prefetch_related('beds').all()
    return render(request, 'beds/list.html', {'beds': beds, 'rooms': rooms})

@login_required
def bed_dashboard(request):
    rooms = Room.objects.prefetch_related('beds').all()
    return render(request, 'beds/dashboard.html', {'rooms': rooms})
