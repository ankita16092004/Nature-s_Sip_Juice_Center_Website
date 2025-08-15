from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from django.contrib.auth.models import User

from application.models import *

from django.contrib import messages

from application.models import enquiry_table
from application.models import franchise_table

# Create your views here.

def index(request):
    return render(request,'index.html')

def aboutus(request):
    return render(request, 'about.html')

def menus(request):
    return render(request, 'services.html')

def contactus(request):
    if request.method == "POST":
        a = request.POST.get('name')
        b = request.POST.get('email')
        c = request.POST.get('phone')
        d = request.POST.get('message')
        enquiry = enquiry_table(name = a, email = b, phone = c, message = d)
        enquiry.save()

        messages.success(request, 'Enquiry Form Submitted Successfully...')
        
    return render(request, 'contact.html')

def franchise(request):
    if request.method == "POST":
        a = request.POST.get('name')
        b = request.POST.get('email')
        c = request.POST.get('phone')
        d = request.POST.get('address')
        e = request.POST.get('cactivity')
        f = request.POST.get('message')
        franchise = franchise_table(name = a, email = b, phone = c, address = d, cactivity = e, message = f)
        franchise.save()

        messages.success(request, 'Franchise Request Form Submitted Successfully...')

    return render(request, 'franchise.html')

def login_user(request):
    if request.method == "POST":
        a = request.POST['username']
        b = request.POST['password']
        
        user = authenticate(request, username = a, password = b)

        if user is not None:
            # is not None is keyword None 'N' is capital which check above user (username and password) is available in database or not

            login(request, user)
            request.session['username'] = a
            # Redirect to a success page.
            return redirect('dashboarddemo')
            # redirect('dashboard') - dashboard is a technical name not a path name, give technical name of that function from where dashboard.html page will render
            
            # from django.shortcuts import redirect, render - this module we need to import in same file, to access redirect() where only path name should be call
        else:
            # display 'invalid login' error message
            messages.error(request, 'In-correct username or password!..')    
        
    return render(request, 'login.html')


@login_required(login_url='login')
def dashboard(request):

    username = request.session.get('username')
    return render(request, 'dashboard/index.html' , {'username':username} )


def logout_user(request):
    logout(request)
    return redirect('/')

@login_required(login_url='login')
def enquiry_details(request):

    data = enquiry_table.objects.all()

    records = { 'abc':data }

    return render(request, 'dashboard/tables.html', records)
    
@login_required(login_url='login')
def franchise_details(request):

    data = franchise_table.objects.all()

    records = { 'abc':data }

    return render(request, 'dashboard/franreq.html', records)

def change_password(request):
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_new_password = request.POST.get('confirm_new_password')
        
        
        user = User.objects.get(username=request.user.username)
        if not user.check_password(current_password):
            messages.error(request, "Current password is incorrect.")
            return redirect('change_password')
        
        user.set_password(new_password)
        user.save()
        messages.success(request, 'Your password was successfully updated!')
        return redirect('change_password')
    
    return render(request, 'dashboard/change_password.html')




