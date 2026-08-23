from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login

# Create your views here.
def home(request):
    users = User.objects.all()
    return render(request, "accounts/accounts.html", {"users": users})

def user_login(request):
    return render(request, 'accounts/login.html')

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = User.objects.create_user(
            username = username,
            password = password
        )
        login(request, user)
        return redirect('home')
    return render(request, 'accounts/register.html')
