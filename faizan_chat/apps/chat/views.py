from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Message
from django.db.models import Q



# Create your views here.
@login_required
def ChatRoom(request, username):
    r = User.objects.filter(username = username).first()
    messages = Message.objects.filter(
        (Q(sender = request.user) & Q(receiver=r)) |
        (Q(sender = r) & Q(receiver= request.user)) 
    )

    return render(request, "chat/chat.html",{"r":r, "messages": messages})