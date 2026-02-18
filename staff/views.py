from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import StaffProfile, Attendance

@login_required
def staff_list(request):
    staff = StaffProfile.objects.select_related('user').all()
    return render(request, 'staff/list.html', {'staff': staff})

@login_required
def attendance_list(request):
    attendance = Attendance.objects.select_related('staff__user').all()
    return render(request, 'staff/attendance.html', {'attendance': attendance})
