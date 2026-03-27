from django.shortcuts import render, redirect
from .models import Task

# Create your views here.
def index(request):
    if request.method == "POST":
        title = request.POST.get("title")
        Task.objects.create(title=title)
        return redirect('/')

    tasks = Task.objects.all()
    return render(request, "index.html", {"tasks": tasks})


def delete(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('/')
