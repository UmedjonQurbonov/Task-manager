from django.shortcuts import render, redirect, get_object_or_404
from .models import Task, Category


def task_list_view(request):
    tasks = Task.objects.all()
    return render(request, 'tasks_list.html', {'tasks': tasks})

def task_create_view(request):
    categories = Category.objects.all()

    if request.method == 'POST':
        title = request.POST.get('title', '')
        category_id = request.POST.get('category')
        category = Category.objects.get(id=category_id) if category_id else None

        Task.objects.create(
            title=title,
            category=category,
            is_done=False
        )
        return redirect('task_list')

    return render(request, 'task_create.html', {'categories': categories})
     
def task_update_view(request, pk):
    task = get_object_or_404(Task, id=pk)
    categories = Category.objects.all()

    if request.method == 'POST':
        task.title = request.POST['title']
        category_id = request.POST['category']
        task.category = Category.objects.get(id=category_id)
        task.is_done = 'is_done' in request.POST
        task.save()
        return redirect('task_list')

    return render(request, 'task_update.html', {'task': task, 'categories': categories})

def task_delete_view(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task.delete()
        return redirect('task_list')

    return render(request, 'task_delete.html', {'task': task})
