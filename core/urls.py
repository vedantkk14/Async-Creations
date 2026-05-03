"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.db import router
from django.contrib import admin
from django.urls import path

from starter.views import *
from accounts.views import *
from photographers_reg.views import *

urlpatterns = [
    path(route='', view=home_pg, name="home_pg"),

    path(route='registration-page/', view=registration_page, name='registration-page'),
    path(route='login-page/', view=login_page, name='login-page'),
    path(route='logout/', view=logout_page, name='logout'),

    path(route='under-construction/', view=under_construction, name="under_construction"),


    # photographers-registration form
    path(route='photographers_registration/', view=photographers_registration, name='photographers_registration'),


    path("admin/", admin.site.urls),
]
