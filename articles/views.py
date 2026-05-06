from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model

from .models import Article, Rating, Bookmark, Category

User = get_user_model()

def index(request):
    articles = Article.objects.filter(is_approved=True).order_by('-created_at')
    return render(request, 'index.html', {'articles': articles})


def article_detail(request, id):
    article = get_object_or_404(Article, id=id)
    return render(request, 'article_detail.html', {'article': article})

@login_required
def create_article(request):
    categories = Category.objects.all()

    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        image = request.FILES.get('image')
        category_id = request.POST.get('category')

        if title and content and category_id:
            Article.objects.create(
                author=request.user,
                title=title,
                content=content,
                image=image,
                category_id=category_id,
                is_approved=True
            )

        return redirect('home')

    return render(request, 'create_article.html', {
        'categories': categories
    })

@login_required
def rate_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    if request.method == 'POST':
        value = request.POST.get('value')

        if value:
            Rating.objects.update_or_create(
                user=request.user,
                article=article,
                defaults={'value': int(value)}
            )

    return redirect('article_detail', id=article.id)

@login_required
def add_bookmark(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    if request.method == 'POST':
        Bookmark.objects.get_or_create(
            user=request.user,
            article=article
        )

    return redirect('article_detail', id=article.id)


@login_required
def my_bookmarks(request):
    bookmarks = Bookmark.objects.filter(user=request.user)
    return render(request, 'bookmarks.html', {'bookmarks': bookmarks})


def category_page(request, slug):
    category = get_object_or_404(Category, slug=slug)

    articles = Article.objects.filter(
        category=category,
        is_approved=True
    ).order_by('-created_at')

    return render(request, 'index.html', {
        'articles': articles
    })

def profile(request, username):
    user = get_object_or_404(User, username=username)

    articles = Article.objects.filter(author=user).order_by('-created_at')

    return render(request, 'profile.html', {
        'profile_user': user,
        'articles': articles
    })

@login_required
def edit_article(request, id):
    article = get_object_or_404(Article, id=id)

    user = request.user

    if user != article.author and not user.is_staff and not user.is_superuser:
        return redirect('home')

    if request.method == 'POST':
        article.title = request.POST.get('title')
        article.content = request.POST.get('content')

        if request.FILES.get('image'):
            article.image = request.FILES.get('image')

        article.save()
        return redirect('article_detail', id=article.id)

    return render(request, 'edit_article.html', {'article': article})

@login_required
def delete_article(request, id):
    article = get_object_or_404(Article, id=id)

    user = request.user

    if user.is_superuser:
        if request.method == "POST":
            article.delete()
        return redirect('home')

    if user.is_staff:
        if request.method == "POST":
            article.delete()
        return redirect('home')

    if user == article.author:
        if request.method == "POST":
            article.delete()
        return redirect('home')

    return redirect('home')