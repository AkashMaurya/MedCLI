from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Appointment
from patients.models import Patient
from accounts.models import User

@login_required
def appointment_list(request):
    appointments = Appointment.objects.select_related('patient__user', 'doctor').all()
    return render(request, 'appointments/list.html', {'appointments': appointments})

@login_required
def appointment_calendar(request):
    appointments = Appointment.objects.select_related('patient__user', 'doctor').all()
    return render(request, 'appointments/calendar.html', {'appointments': appointments})

@login_required
def appointment_add(request):
    if request.method == 'POST':
        patient_id = request.POST.get('patient')
        doctor_id = request.POST.get('doctor')
        appointment_date = request.POST.get('appointment_date')
        appointment_time = request.POST.get('appointment_time')
        reason = request.POST.get('reason')
        notes = request.POST.get('notes', '')

        if patient_id and doctor_id and appointment_date and appointment_time:
            from datetime import datetime
            Appointment.objects.create(
                patient_id=patient_id,
                doctor_id=doctor_id,
                appointment_date=appointment_date,
                appointment_time=datetime.strptime(appointment_time, '%H:%M').time(),
                reason=reason,
                status='scheduled'
            )
            messages.success(request, 'Appointment booked successfully!')
            return redirect('appointments:list')
        else:
            messages.error(request, 'Please fill in all required fields.')

    patients = Patient.objects.select_related('user').all()
    doctors = User.objects.filter(role='doctor')
    return render(request, 'appointments/add.html', {'patients': patients, 'doctors': doctors})

@login_required
def appointment_detail(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    return render(request, 'appointments/detail.html', {'appointment': appointment})
