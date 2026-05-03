from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib import admin
from django.contrib.sessions import base_session
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

def registration_page(request):

    if request.method != 'POST':
        return render(request, 'accounts/registration-page.html', context={'title' : 'Registration Page | Async Creations', 'hide_nav': True})
    username = request.POST.get('username').strip()
    first_name = request.POST.get('first_name').strip()
    last_name = request.POST.get('last_name').strip()
    email = request.POST.get('email').strip()
    password = request.POST.get('password')

    # Empty check
    if not username or not email or not password or not first_name:
        messages.error(request, "All fields are required!")
        return redirect('/registration-page/')

    # Password strength
    if len(password) < 6:
        messages.error(request, "Password must be at least 6 characters")
        return redirect('/registration-page/')

    # Email exists
    if User.objects.filter(email__iexact=email).exists():
        messages.info(request, 'Account already exists, please login.')
        return redirect('/registration-page/')

    # Username exists
    if User.objects.filter(username__iexact=username).exists():
        messages.info(request, 'Username already taken!')
        return redirect('/registration-page/')

    # Create user (correct way)
    User.objects.create_user(
        username=username,
        first_name=first_name,
        last_name=last_name,
        email=email,
        password=password
    )

    messages.success(request, 'Account created successfully!')
    return redirect('/registration-page/')


def login_page(request):

    if request.method == "POST":

        username = request.POST.get('username').strip()
        password = request.POST.get('password')
        remember = request.POST.get('remember')

        if not username or not password:
            messages.info(request, 'Invalid Credentials')
            return redirect('/login-page/')
        
        if not User.objects.filter(username = username).exists():
            messages.error(request, 'Username not valid!')
            return redirect('/login-page/')
        
        user_validation = authenticate(username = username, password=password)

        if user_validation is None:
            messages.error(request, 'Invalid login Credentials!')
            return redirect('/login-page/')
        else:
            login(request, user_validation)
            if not remember:
                request.session.set_expiry(0)
            else:
                request.session.set_expiry(172800)
            return redirect('/')


    return render(request, 'accounts/login-page.html', context={'title' : 'Login Page | Async Creations', 'hide_nav': True})

def logout_page(request):

    logout(request)
    return redirect('/login-page/')

