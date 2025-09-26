from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def Home(request):
    return render(request, 'index.html')

def RegisterView(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        user_error = False

        if User.objects.filter(username=username):
            user_error = True
            messages.error(request, "User Already exist")
        
        if User.objects.filter(email=email):
            user_error = True
            messages.error(request, "Email Already exist")
        
        if len(password) < 6:
            user_error = True
            messages.error(request, "Password must be at least 6 characters")

        if user_error:
            return redirect('register')
        else:
            new_user = User.objects.create_user(
                username=username,
                first_name=first_name,
                last_name=last_name,
                email=email,
                password=password
            )
            messages.success(request, "Acount Created successfully")
            return redirect('login')

    return render(request, 'register.html')

def LoginView(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "User or password invalid")
            return redirect('login')
        
    return render(request, 'login.html')
    

def LogoutView(request):
    logout(request)

    return redirect('login')