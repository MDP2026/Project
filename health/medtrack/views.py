from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError

def home_view(request):
    return render(request,'medtrack/index.html')

def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            # Create the user in DB
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()

            messages.success(request, "Signup successful! Please log in.")
            return redirect("login")  # Go to login page after signup
        except IntegrityError:
            # Username already exists
            messages.error(request, "Username already exists. Please choose another.")
        except Exception as e:
            # Any other DB error
            messages.error(request, "Signup failed. Please try again.")
            
    print("Signup form submitted:", username, email)
    return render(request, "medtrack/signup.html")


def login_view(request):
    if request.method == "POST":
        username_or_email = request.POST.get("username")
        password = request.POST.get("password")

        # Allow login by username OR email
        try:
            user_obj = User.objects.get(email=username_or_email)
            username = user_obj.username
        except User.DoesNotExist:
            username = username_or_email

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')  # ✅ Redirect to dashboard page after login
        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')

    return render(request, "medtrack/login.html")


@login_required(login_url='login')
def dashboard_view(request):
    return render(request, "medtrack/dashboard.html")


def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('login')
