from django.urls import path
from . import views

urlpatterns = [
    path('admin-panel/', views.admin_panel_view, name='admin_panel'),
    path('search/users/', views.search_users_view, name='search_users'),
]