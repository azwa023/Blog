from .models import Post
from django.shortcuts import render, get_object_or_404

def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    recent_posts = Post.objects.all().order_by('-created_at')[:5] # Ambil 5 terbaru untuk sidebar
    return render(request, 'myproject/myproject_list.html', {
        'posts': posts,
        'recent_posts': recent_posts
    })

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    recent_posts = Post.objects.all().order_by('-created_at')[:5] # Tambahkan ini juga
    return render(request, 'myproject/post_detail.html', {
        'post': post,
        'recent_posts': recent_posts
    })

def about(request):
    return render(request, 'myproject/about.html')