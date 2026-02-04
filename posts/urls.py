from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('post/<int:pk>/', views.post_detail_view, name='post_detail'),
    path('post/create/', views.post_create_view, name='post_create'),
    path('post/<int:pk>/delete/', views.post_delete_view, name='post_delete'),
    path('post/<int:pk>/like/', views.post_like_view, name='post_like'),
    path('post/<int:pk>/dislike/', views.post_dislike_view, name='post_dislike'),
    path('search/posts/', views.search_posts_view, name='search_posts'),
]