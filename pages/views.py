from django.shortcuts import render
from django.db.models import Q
from accounts.decorators import admin_required
from accounts.models import User


@admin_required
def admin_panel_view(request):
    """Панель администратора"""
    users = User.objects.exclude(pk=request.user.pk).order_by('-posts_count')

    context = {
        'users': users
    }
    return render(request, 'pages/admin_panel.html', context)


def search_users_view(request):
    """Поиск пользователей"""
    query = request.GET.get('q', '')
    users = User.objects.none()

    if query:
        users = User.objects.filter(
            Q(username__icontains=query) | Q(name__icontains=query)
        ).exclude(username=request.user.username if request.user.is_authenticated else None)

    context = {
        'users': users,
        'query': query
    }
    return render(request, 'pages/search_users.html', context)