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
