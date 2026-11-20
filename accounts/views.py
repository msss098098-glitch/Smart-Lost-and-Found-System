from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from .models import UserProfile

def register(request):
    if request.method=='POST':
        name=request.POST.get('name','').strip(); email=request.POST.get('email','').strip().lower(); password=request.POST.get('password','')
        if not name or not email or len(password)<8: messages.error(request,'Enter a name, valid email, and password of at least 8 characters.')
        elif User.objects.filter(username=email).exists(): messages.error(request,'This email is already registered.')
        else:
            user=User.objects.create_user(username=email,email=email,password=password,first_name=name); UserProfile.objects.create(user=user); login(request,user); return redirect('dashboard')
    return render(request,'accounts/register.html')

def login_view(request):
    if request.method=='POST':
        user=authenticate(request,username=request.POST.get('email','').lower(),password=request.POST.get('password',''))
        if user: login(request,user); return redirect(request.GET.get('next','dashboard'))
        messages.error(request,'Invalid email or password.')
    return render(request,'accounts/login.html')

def logout_view(request): logout(request); return redirect('home')
