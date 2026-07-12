from django.shortcuts import render, redirect

# Create your views here.
from .models import Comment

def comments(request):
    if request.method == "POST":
        text = request.POST.get("text")
        if text:
            Comment.objects.create(text=text)
        return redirect("comments")
    all_comments = Comment.objects.all().order_by("-created_at")
    return render(request, "comments/index.html", {"comments": all_comments})