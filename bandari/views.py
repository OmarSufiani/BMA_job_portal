from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.template import loader
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import AuthenticationForm
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from .forms import *
from .models import *
from django.http import HttpResponse


from .models import EmploymentDetail
# Academic Qualification



@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

def add_record(request):
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Record added successfully!")
            return redirect('add_record')
        else:
            messages.error(request, "Please fill all required fields.")
    else:
        form = CustomUserForm()

    return render(request, 'add_record.html', {'form': form})
# Your custom model

def profile(request):
    return render(request, 'profile.html')


def logout_view(request):
    logout(request)
    return redirect('login')  # Replace 'login' with the name of your login URL

# Create User
def add_user(request):
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'User added successfully.')
            return redirect('list_users')
    else:
        form = CustomUserForm()
    return render(request, 'users/add.html', {'form': form})

def edit_user(request, user_id):
    user = get_object_or_404(User, pk=user_id)  # ✅ must be real user

    if request.method == 'POST':
        form = UserEditForm(request.POST, instance=user)  # ✅ instance is passed
        if form.is_valid():
            form.save()
            messages.success(request, 'User updated successfully.')
            return redirect('list_users')
    else:
        form = UserEditForm(instance=user)

    return render(request, 'users/edit.html', {'form': form, 'user': user})

# Delete User
def delete_user(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    user.delete()
    messages.success(request, 'User deleted successfully.')
    return redirect('list_users')

# List Users
def list_users(request):
    users = User.objects.all()
    return render(request, 'users/list_users.html', {'users': users})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')  # Already logged in

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            # 🔍 Authenticate by email, not username
            try:
                user = User.objects.get(email=email)
                user = authenticate(request, username=user.username, password=password)
                if user is not None:
                    login(request, user)
                    return redirect('dashboard')
                else:
                    messages.error(request, 'Invalid password.')
            except User.DoesNotExist:
                messages.error(request, 'No user with this email exists.')
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})



# bandari/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .forms import EmploymentDetailForm
from .models import EmploymentDetail


# ADD EMPLOYMENT
def employmentAdd(request):
    if request.method == "POST":
        form = EmploymentDetailForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("employment_list")
    else:
        form = EmploymentDetailForm()

    return render(request, "employment/employment_add.html", {"form": form})


# LIST EMPLOYMENT
def employmentList(request):
    employment = EmploymentDetail.objects.all()
    return render(request, "employment/employment_list.html", {"employment": employment})


# UPDATE EMPLOYMENT
def employmentUpdate(request, pk):
    record = get_object_or_404(EmploymentDetail, pk=pk)
    if request.method == "POST":
        form = EmploymentDetailForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return redirect("employment_list")
    else:
        form = EmploymentDetailForm(instance=record)

    return render(request, "employment/employment_edit.html", {"form": form})


# DELETE EMPLOYMENT
def employmentDelete(request, pk):
    record = get_object_or_404(EmploymentDetail, pk=pk)
    record.delete()
    return redirect("employment_list")
