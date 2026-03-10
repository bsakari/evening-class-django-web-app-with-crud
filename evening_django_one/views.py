from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import UserRegistrationForm


def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def gallery(request):
    return render(request, 'gallery.html')

def register(request):
    form = UserRegistrationForm()
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "User registered successfully!")
            return redirect("login-url")
    context = {'form': form}
    return render(request, 'register.html', context)

