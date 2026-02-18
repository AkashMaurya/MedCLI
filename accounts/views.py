from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from patients.models import Patient
from appointments.models import Appointment
from inventory.models import Medicine
from beds.models import Bed
from billing.models import Bill
from datetime import date
from .models import Announcement


def home(request):
    """Public home page"""
    context = {
        'total_doctors': 100,
        'total_patients': Patient.objects.count(),
        'total_beds': Bed.objects.count(),
        'announcements': Announcement.objects.filter(is_active=True).order_by('-created_at')[:3],
    }
    return render(request, 'accounts/home.html', context)


def about(request):
    """Public about page"""
    return render(request, 'accounts/about.html')


class AnnouncementListView(ListView):
    model = Announcement
    template_name = 'accounts/announcements.html'
    context_object_name = 'announcements'
    ordering = ['-created_at']

    def get_queryset(self):
        queryset = super().get_queryset()
        if not self.request.user.is_authenticated:
            queryset = queryset.filter(is_active=True)
        return queryset


class AnnouncementCreateView(LoginRequiredMixin, CreateView):
    model = Announcement
    template_name = 'accounts/announcement_form.html'
    fields = ['title', 'content', 'is_active']
    success_url = reverse_lazy('accounts:announcements')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class AnnouncementUpdateView(LoginRequiredMixin, UpdateView):
    model = Announcement
    template_name = 'accounts/announcement_form.html'
    fields = ['title', 'content', 'is_active']
    success_url = reverse_lazy('accounts:announcements')


class AnnouncementDeleteView(LoginRequiredMixin, DeleteView):
    model = Announcement
    success_url = reverse_lazy('accounts:announcements')


@login_required
def dashboard(request):
    user = request.user
    context = {
        'total_patients': Patient.objects.count(),
        'total_appointments': Appointment.objects.filter(appointment_date=date.today()).count(),
        'available_beds': Bed.objects.filter(status='available').count(),
        'low_stock_medicines': Medicine.objects.filter(quantity__lte=20).count(),
        'pending_bills': Bill.objects.filter(status='pending').count(),
        'recent_appointments': Appointment.objects.select_related('patient__user', 'doctor').order_by('-created_at')[:5],
        'announcements': Announcement.objects.filter(is_active=True).order_by('-created_at')[:5],
    }
    return render(request, 'accounts/dashboard.html', context)


@login_required
def profile(request):
    return render(request, 'accounts/profile.html')
