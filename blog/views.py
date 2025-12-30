from django.shortcuts import render, get_object_or_404, redirect
from .models import BlogPost
from django.contrib import messages

def index(request):
    """Display all blog posts"""
    posts = BlogPost.objects.all().order_by('-created_date')
    return render(request, 'blog/index.html', {'posts': posts})

def post_detail(request, pk):
    """Display full details of a single blog post"""
    post = get_object_or_404(BlogPost, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})

def post_create(request):
    """Create a new blog post"""
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        content = request.POST.get('content')
        image = request.FILES.get('image')
        
        if title and author and content:
            post = BlogPost.objects.create(
                title=title,
                author=author,
                content=content,
                image=image if image else None
            )
            messages.success(request, 'Blog post created successfully!')
            return redirect('detail', pk=post.pk)
        else:
            messages.error(request, 'Please fill in all required fields.')
    
    return render(request, 'blog/post_form.html', {'form_title': 'Add New Blog Post'})

def post_update(request, pk):
    """Edit an existing blog post"""
    post = get_object_or_404(BlogPost, pk=pk)
    
    if request.method == 'POST':
        post.title = request.POST.get('title', post.title)
        post.author = request.POST.get('author', post.author)
        post.content = request.POST.get('content', post.content)
        
        if request.FILES.get('image'):
            post.image = request.FILES.get('image')
        
        if post.title and post.author and post.content:
            post.save()
            messages.success(request, 'Blog post updated successfully!')
            return redirect('detail', pk=post.pk)
        else:
            messages.error(request, 'Please fill in all required fields.')
    
    context = {
        'post': post,
        'form_title': 'Edit Blog Post'
    }
    return render(request, 'blog/post_form.html', context)

def post_delete(request, pk):
    """Delete a blog post"""
    post = get_object_or_404(BlogPost, pk=pk)
    
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Blog post deleted successfully!')
        return redirect('index')
    
    return render(request, 'blog/confirm_delete.html', {'post': post})
