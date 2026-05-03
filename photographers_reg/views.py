from django.shortcuts import render, redirect
from django.contrib import messages


def photographers_registration(request):

    messages.success(request, "Registration page loaded successfully....")
    return render(request, "photographers_reg.html", context={'title' : 'Registration Page | Async Creations'})
    