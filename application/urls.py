"""
URL configuration for Natures_Sip project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.contrib import admin
from django.urls import path
from application import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name ='home'),
    path('aboutus/', views.aboutus, name ='aboutus' ),
    path('menus/', views.menus, name ='menus' ),
    path('contactus/', views.contactus, name ='contactus' ),
    path('franchise/', views.franchise, name ='franchise' ),
    path('login/', views.login_user, name ='login' ),
    path('dashboard/', views.dashboard, name ='dashboarddemo' ),
    path('logout/', views.logout_user, name ='logout'),
    path('enquiry-details/', views.enquiry_details, name='enquiry_details'),
    path('franchise-details/', views.franchise_details, name='franchise_details'),
    path('change_password/', views.change_password, name='change_password'),
    

    
]
