from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Category, Product, Profile


def landing(request):
    categories = Category.objects.all()
    products = Product.objects.filter(is_available=True)[:8]
    return render(request, 'main.html', {
        'categories': categories,
        'products': products,
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            # Create profile if it doesn't exist
            Profile.objects.get_or_create(user=user)
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        address = request.POST.get('address')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken.')
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1
            )
            # Safely get or create profile
            profile, created = Profile.objects.get_or_create(user=user)
            profile.address = address
            profile.save()
            login(request, user)
            messages.success(request, f'Welcome, {username}!')
            return redirect('home')

    return render(request, 'register.html')