from django.contrib import auth, messages
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render


def register(req: HttpRequest)->HttpResponse:
    # Create User form on GET
    user_form = UserCreationForm()
    # POST if data submitted
    if req.method == 'POST':
        user_form = UserCreationForm(req.POST)
        if user_form.is_valid(): 
            user_form.save()
            messages.success(req, "User created successfully")
            return redirect('home')
        else:
            messages.error(req, "Invalid details, Try again.")
            return redirect('register')
            
    return render(req, 'accounts/register.html', {'form': user_form})

def login(req: HttpRequest)->HttpResponse:
    # Create login form on GET
    login_form = AuthenticationForm()
    # POST if data is submitted
    if req.method == "POST":
        login_form = AuthenticationForm(req, req.POST)
        if login_form.is_valid():
            user = login_form.get_user()
            auth.login(req, user) # login
            messages.success(req, f'{user} Logged in successfully')
            return redirect('home')
        
    return render(req, 'accounts/login.html', {'form': login_form})


def logout(req: HttpRequest)->HttpResponse:
    auth.logout(req)
    return redirect('home')