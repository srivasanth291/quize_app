from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from .models import User

# Create your views here.
def login_view(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        if not username or not password:
            return render(request,'account/login.html',{'error':'ALL feild required'})
        user=authenticate(request,username=username,password=password)
        print(user)
        if user is not None:
            login(request,user)
            return redirect('profile')
        else:
            return render(request,'account/login.html',{'error':"invalid usernema or password"})
        

    return render(request,'account/login.html')

def register(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')
    
        if not username or not password or not email:
            return render(request,'account/register.html',{'error':'all fields required'})
        if User.objects.filter(email=email).exists():
            return render(request,'account/register.html',{'error':'email already exists'}) 

        user=User.objects.create_user(username=username,password=password,email=email)
        return redirect('login')
    return render(request,'account/register.html')

def profile(request):
    return render(request,'account/profile.html') 