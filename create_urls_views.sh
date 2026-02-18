#!/bin/bash

# Appointments
cat > appointments/urls.py << 'EOF'
from django.urls import path
from . import views

app_name = 'appointments'

urlpatterns = [
    path('', views.appointment_list, name='list'),
    path('calendar/', views.appointment_calendar, name='calendar'),
    path('add/', views.appointment_add, name='add'),
    path('<int:pk>/', views.appointment_detail, name='detail'),
]
EOF

cat > appointments/views.py << 'EOF'
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Appointment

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
    return render(request, 'appointments/add.html')

@login_required
def appointment_detail(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    return render(request, 'appointments/detail.html', {'appointment': appointment})
EOF

# Inventory
cat > inventory/urls.py << 'EOF'
from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('', views.medicine_list, name='list'),
    path('add/', views.medicine_add, name='add'),
    path('<int:pk>/', views.medicine_detail, name='detail'),
    path('alerts/', views.medicine_alerts, name='alerts'),
]
EOF

cat > inventory/views.py << 'EOF'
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
    medicine = get_object_or_create(Medicine, pk=pk)
    return render(request, 'inventory/detail.html', {'medicine': medicine})

@login_required
def medicine_alerts(request):
    low_stock = Medicine.objects.filter(quantity__lte=20)
    return render(request, 'inventory/alerts.html', {'medicines': low_stock})
EOF

# Beds
cat > beds/urls.py << 'EOF'
from django.urls import path
from . import views

app_name = 'beds'

urlpatterns = [
    path('', views.bed_list, name='list'),
    path('dashboard/', views.bed_dashboard, name='dashboard'),
]
EOF

cat > beds/views.py << 'EOF'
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
EOF

# Billing
cat > billing/urls.py << 'EOF'
from django.urls import path
from . import views

app_name = 'billing'

urlpatterns = [
    path('', views.bill_list, name='list'),
    path('add/', views.bill_add, name='add'),
    path('<int:pk>/', views.bill_detail, name='detail'),
]
EOF

cat > billing/views.py << 'EOF'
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
EOF

# EMR
cat > emr/urls.py << 'EOF'
from django.urls import path
from . import views

app_name = 'emr'

urlpatterns = [
    path('', views.record_list, name='list'),
    path('add/', views.record_add, name='add'),
    path('<int:pk>/', views.record_detail, name='detail'),
]
EOF

cat > emr/views.py << 'EOF'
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
EOF

# Lab
cat > lab/urls.py << 'EOF'
from django.urls import path
from . import views

app_name = 'lab'

urlpatterns = [
    path('', views.lab_order_list, name='list'),
    path('tests/', views.lab_test_list, name='tests'),
    path('add/', views.lab_order_add, name='add'),
    path('<int:pk>/', views.lab_order_detail, name='detail'),
]
EOF

cat > lab/views.py << 'EOF'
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
EOF

# Chat
cat > chat/urls.py << 'EOF'
from django.urls import path
from . import views

app_name = 'chat'

urlpatterns = [
    path('', views.message_list, name='list'),
    path('tickets/', views.ticket_list, name='tickets'),
]
EOF

cat > chat/views.py << 'EOF'
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Message, SupportTicket

@login_required
def message_list(request):
    messages = Message.objects.filter(recipient=request.user).order_by('-created_at')
    return render(request, 'chat/list.html', {'messages': messages})

@login_required
def ticket_list(request):
    tickets = SupportTicket.objects.all()
    return render(request, 'chat/tickets.html', {'tickets': tickets})
EOF

# Staff
cat > staff/urls.py << 'EOF'
from django.urls import path
from . import views

app_name = 'staff'

urlpatterns = [
    path('', views.staff_list, name='list'),
    path('attendance/', views.attendance_list, name='attendance'),
]
EOF

cat > staff/views.py << 'EOF'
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
EOF

# Reports
cat > reports/urls.py << 'EOF'
from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.report_list, name='list'),
    path('analytics/', views.analytics_dashboard, name='analytics'),
]
EOF

cat > reports/views.py << 'EOF'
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
EOF

echo "All URLs and views created successfully!"
