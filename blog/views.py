from django.shortcuts import render, redirect
from .models import Post

# Show all blog posts
def home(request):
    posts = Post.objects.all().order_by('-created_date')
    return render(request, 'home.html', {'posts': posts})

# Show single blog post
def detail(request, id):
    post = Post.objects.get(id=id)
    return render(request, 'detail.html', {'post': post})

# Create new blog post
def create(request):
    if request.method == 'POST':
        title = request.POST['title']
        author = request.POST['author']
        content = request.POST['content']
        Post.objects.create(title=title, author=author, content=content)
        return redirect('home')
    return render(request, 'create.html')