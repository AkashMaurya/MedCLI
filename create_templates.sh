#!/bin/bash

# Patients List
cat > templates/patients/list.html << 'EOF'
{% extends 'base.html' %}
{% block title %}Patients{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex items-center justify-between">
        <h1 class="text-3xl font-bold">Patients</h1>
        <a href="{% url 'patients:add' %}" class="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700">
            <i class="fas fa-plus mr-2"></i>Add Patient
        </a>
    </div>
    <div class="bg-white dark:bg-gray-800 rounded-lg shadow overflow-hidden">
        <table class="min-w-full divide-y divide-gray-200 dark:divide-gray-700">
            <thead class="bg-gray-50 dark:bg-gray-700">
                <tr>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Patient ID</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Name</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Blood Group</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Type</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Actions</th>
                </tr>
            </thead>
            <tbody class="divide-y divide-gray-200 dark:divide-gray-700">
                {% for patient in patients %}
                <tr>
                    <td class="px-6 py-4 text-sm">{{ patient.patient_id }}</td>
                    <td class="px-6 py-4 text-sm">{{ patient.user.get_full_name }}</td>
                    <td class="px-6 py-4 text-sm">{{ patient.blood_group|default:"N/A" }}</td>
                    <td class="px-6 py-4 text-sm">{{ patient.get_patient_type_display }}</td>
                    <td class="px-6 py-4 text-sm">
                        <a href="{% url 'patients:detail' patient.pk %}" class="text-blue-600 hover:text-blue-700">View</a>
                    </td>
                </tr>
                {% empty %}
                <tr>
                    <td colspan="5" class="px-6 py-4 text-center text-gray-500">No patients found</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>
{% endblock %}
EOF

# Appointments List
cat > templates/appointments/list.html << 'EOF'
{% extends 'base.html' %}
{% block title %}Appointments{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex items-center justify-between">
        <h1 class="text-3xl font-bold">Appointments</h1>
        <div class="space-x-2">
            <a href="{% url 'appointments:calendar' %}" class="px-4 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700">
                <i class="fas fa-calendar mr-2"></i>Calendar View
            </a>
            <a href="{% url 'appointments:add' %}" class="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700">
                <i class="fas fa-plus mr-2"></i>Book Appointment
            </a>
        </div>
    </div>
    <div class="bg-white dark:bg-gray-800 rounded-lg shadow overflow-hidden">
        <table class="min-w-full divide-y divide-gray-200 dark:divide-gray-700">
            <thead class="bg-gray-50 dark:bg-gray-700">
                <tr>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Token</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Patient</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Doctor</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Date & Time</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Status</th>
                </tr>
            </thead>
            <tbody class="divide-y divide-gray-200 dark:divide-gray-700">
                {% for appointment in appointments %}
                <tr>
                    <td class="px-6 py-4 text-sm font-medium">{{ appointment.token_number|default:"—" }}</td>
                    <td class="px-6 py-4 text-sm">{{ appointment.patient.user.get_full_name }}</td>
                    <td class="px-6 py-4 text-sm">{{ appointment.doctor.get_full_name }}</td>
                    <td class="px-6 py-4 text-sm">{{ appointment.appointment_date }} {{ appointment.appointment_time }}</td>
                    <td class="px-6 py-4"><span class="px-2 py-1 text-xs rounded bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200">{{ appointment.get_status_display }}</span></td>
                </tr>
                {% empty %}
                <tr>
                    <td colspan="5" class="px-6 py-4 text-center text-gray-500">No appointments found</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>
{% endblock %}
EOF

# Inventory List
cat > templates/inventory/list.html << 'EOF'
{% extends 'base.html' %}
{% block title %}Inventory{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex items-center justify-between">
        <h1 class="text-3xl font-bold">Medicine Inventory</h1>
        <a href="{% url 'inventory:add' %}" class="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700">
            <i class="fas fa-plus mr-2"></i>Add Medicine
        </a>
    </div>
    <div class="bg-white dark:bg-gray-800 rounded-lg shadow overflow-hidden">
        <table class="min-w-full divide-y divide-gray-200 dark:divide-gray-700">
            <thead class="bg-gray-50 dark:bg-gray-700">
                <tr>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Name</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Category</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Quantity</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Price</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Expiry</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Status</th>
                </tr>
            </thead>
            <tbody class="divide-y divide-gray-200 dark:divide-gray-700">
                {% for medicine in medicines %}
                <tr>
                    <td class="px-6 py-4 text-sm font-medium">{{ medicine.name }}</td>
                    <td class="px-6 py-4 text-sm">{{ medicine.get_category_display }}</td>
                    <td class="px-6 py-4 text-sm">{{ medicine.quantity }}</td>
                    <td class="px-6 py-4 text-sm">${{ medicine.unit_price }}</td>
                    <td class="px-6 py-4 text-sm">{{ medicine.expiry_date }}</td>
                    <td class="px-6 py-4">
                        {% if medicine.is_low_stock %}
                        <span class="px-2 py-1 text-xs rounded bg-red-100 text-red-800 dark:bg-red-900 dark:text-red-200">Low Stock</span>
                        {% else %}
                        <span class="px-2 py-1 text-xs rounded bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200">In Stock</span>
                        {% endif %}
                    </td>
                </tr>
                {% empty %}
                <tr>
                    <td colspan="6" class="px-6 py-4 text-center text-gray-500">No medicines found</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>
{% endblock %}
EOF

# Beds List
cat > templates/beds/list.html << 'EOF'
{% extends 'base.html' %}
{% block title %}Beds & Rooms{% endblock %}
{% block content %}
<div class="space-y-6">
    <h1 class="text-3xl font-bold">Beds & Rooms Management</h1>
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {% for room in rooms %}
        <div class="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
            <div class="flex items-center justify-between mb-4">
                <h3 class="text-lg font-semibold">Room {{ room.room_number }}</h3>
                <span class="px-2 py-1 text-xs rounded bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200">{{ room.get_room_type_display }}</span>
            </div>
            <div class="space-y-2 text-sm">
                <p><span class="text-gray-500">Floor:</span> {{ room.floor }}</p>
                <p><span class="text-gray-500">Capacity:</span> {{ room.capacity }} beds</p>
                <p><span class="text-gray-500">Rate:</span> ${{ room.rate_per_day }}/day</p>
                <p><span class="text-gray-500">Available:</span> {{ room.available_beds }}/{{ room.capacity }}</p>
            </div>
            <div class="mt-4 grid grid-cols-4 gap-2">
                {% for bed in room.beds.all %}
                <div class="w-8 h-8 rounded flex items-center justify-center text-xs {% if bed.status == 'available' %}bg-green-200 text-green-800{% elif bed.status == 'occupied' %}bg-red-200 text-red-800{% else %}bg-gray-200 text-gray-800{% endif %}">
                    {{ bed.bed_number|slice:"1:" }}
                </div>
                {% endfor %}
            </div>
        </div>
        {% empty %}
        <p class="col-span-3 text-center text-gray-500">No rooms available</p>
        {% endfor %}
    </div>
</div>
{% endblock %}
EOF

# Billing List
cat > templates/billing/list.html << 'EOF'
{% extends 'base.html' %}
{% block title %}Billing{% endblock %}
{% block content %}
<div class="space-y-6">
    <div class="flex items-center justify-between">
        <h1 class="text-3xl font-bold">Billing & Payments</h1>
        <a href="{% url 'billing:add' %}" class="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700">
            <i class="fas fa-plus mr-2"></i>Create Bill
        </a>
    </div>
    <div class="bg-white dark:bg-gray-800 rounded-lg shadow overflow-hidden">
        <table class="min-w-full divide-y divide-gray-200 dark:divide-gray-700">
            <thead class="bg-gray-50 dark:bg-gray-700">
                <tr>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Bill Number</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Patient</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Total Amount</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Paid</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Balance</th>
                    <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">Status</th>
                </tr>
            </thead>
            <tbody class="divide-y divide-gray-200 dark:divide-gray-700">
                {% for bill in bills %}
                <tr>
                    <td class="px-6 py-4 text-sm font-medium">{{ bill.bill_number }}</td>
                    <td class="px-6 py-4 text-sm">{{ bill.patient.user.get_full_name }}</td>
                    <td class="px-6 py-4 text-sm">${{ bill.total_amount }}</td>
                    <td class="px-6 py-4 text-sm">${{ bill.paid_amount }}</td>
                    <td class="px-6 py-4 text-sm">${{ bill.balance }}</td>
                    <td class="px-6 py-4"><span class="px-2 py-1 text-xs rounded {% if bill.status == 'paid' %}bg-green-100 text-green-800{% elif bill.status == 'pending' %}bg-yellow-100 text-yellow-800{% else %}bg-blue-100 text-blue-800{% endif %}">{{ bill.get_status_display }}</span></td>
                </tr>
                {% empty %}
                <tr>
                    <td colspan="6" class="px-6 py-4 text-center text-gray-500">No bills found</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>
{% endblock %}
EOF

# Create remaining template files
mkdir -p templates/emr templates/lab templates/chat templates/staff templates/reports templates/patients templates/appointments templates/inventory templates/billing templates/beds

for page in detail add edit calendar tests tickets attendance analytics; do
    for dir in patients appointments inventory beds billing emr lab chat staff reports; do
        if [ ! -f "templates/$dir/$page.html" ]; then
            cat > "templates/$dir/$page.html" << TEMPEND
{% extends 'base.html' %}
{% block title %}${dir^} - $page{% endblock %}
{% block content %}
<div class="space-y-6">
    <h1 class="text-3xl font-bold">${dir^} - ${page^}</h1>
    <div class="bg-white dark:bg-gray-800 rounded-lg shadow p-6">
        <p class="text-gray-600 dark:text-gray-400">This page is under development.</p>
    </div>
</div>
{% endblock %}
TEMPEND
        fi
    done
done

echo "All templates created!"
