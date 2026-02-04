from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Post
from .forms import PostCreateForm


def home_view(request):
    """Главная страница с постами"""
    posts = Post.objects.select_related('author').prefetch_related('likes', 'dislikes').all()

    context = {
        'posts': posts
    }
    return render(request, 'posts/home.html', context)


def post_detail_view(request, pk):
    """Детальная страница поста"""
    post = get_object_or_404(
        Post.objects.select_related('author').prefetch_related('likes', 'dislikes'),
        pk=pk
    )

    post.author.update_status()

    user_liked = request.user in post.likes.all() if request.user.is_authenticated else False
    user_disliked = request.user in post.dislikes.all() if request.user.is_authenticated else False

    context = {
        'post': post,
        'user_liked': user_liked,
        'user_disliked': user_disliked
    }
    return render(request, 'posts/post_detail.html', context)


@login_required
def post_create_view(request):
    """Создание поста"""
    if request.method == 'POST':
        form = PostCreateForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Пост успешно создан!')
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostCreateForm()

    return render(request, 'posts/post_create.html', {'form': form})


@login_required
def post_delete_view(request, pk):
    """Удаление поста"""
    post = get_object_or_404(Post, pk=pk)

    if post.author != request.user:
        messages.error(request, 'Вы можете удалять только свои посты')
        return redirect('post_detail', pk=pk)

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Пост удален')
        return redirect('profile')

    return redirect('post_detail', pk=pk)


@login_required
def post_like_view(request, pk):
    """Лайк поста"""
    post = get_object_or_404(Post, pk=pk)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
        messages.info(request, 'Лайк убран')
    else:
        post.likes.add(request.user)
        post.dislikes.remove(request.user)
        messages.success(request, 'Вы поставили лайк')

    return redirect('post_detail', pk=pk)


@login_required
def post_dislike_view(request, pk):
    """Дизлайк поста"""
    post = get_object_or_404(Post, pk=pk)

    if request.user in post.dislikes.all():
        post.dislikes.remove(request.user)
        messages.info(request, 'Дизлайк убран')
    else:
        post.dislikes.add(request.user)
        post.likes.remove(request.user)
        messages.success(request, 'Вы поставили дизлайк')

    return redirect('post_detail', pk=pk)


def search_posts_view(request):
    """Поиск постов"""
    query = request.GET.get('q', '')
    posts = Post.objects.none()

    if query:
        posts = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        ).select_related('author').prefetch_related('likes', 'dislikes')

    context = {
        'posts': posts,
        'query': query
    }
    return render(request, 'posts/search_posts.html', context)