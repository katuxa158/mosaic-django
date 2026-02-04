from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegisterForm, UserLoginForm
from .models import User


def register_view(request):
    """Регистрация пользователя"""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.username}!')
            return redirect('home')
    else:
        form = UserRegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    """Вход пользователя"""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'С возвращением, {user.username}!')
            return redirect('home')
    else:
        form = UserLoginForm()

    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    """Выход пользователя"""
    logout(request)
    messages.info(request, 'Вы вышли из системы')
    return redirect('home')


@login_required
def profile_view(request):
    """Профиль текущего пользователя"""
    posts = request.user.posts.all()
    context = {
        'user_profile': request.user,
        'posts': posts,
        'is_own_profile': True
    }
    return render(request, 'accounts/profile.html', context)


def user_profile_view(request, username):
    """Профиль другого пользователя"""
    user_profile = get_object_or_404(User, username=username)

    # Обновляем статус
    user_profile.update_status()

    posts = user_profile.posts.all()

    context = {
        'user_profile': user_profile,
        'posts': posts,
        'is_own_profile': request.user == user_profile
    }
    return render(request, 'accounts/user_profile.html', context)