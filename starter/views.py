from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required


@login_required(login_url='/login-page/')
def home_pg(request):
    return render(request, "home_pg.html", context={'title' : 'Home Page'})


def under_construction(request):
    return render(request, "under_construction.html", context={'title' : '🚧 Under Construction 🚧'})