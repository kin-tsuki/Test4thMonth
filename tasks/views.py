from django.shortcuts import render, redirect
from tasks.models import Task, Category
from tasks.forms import SearchForm, CreateTaskForm

def home_page_view(request):
    return render(request, "base.html")

def tasks_list_view(request):
    tasks = Task.objects.all()
    form = SearchForm()

    if request.method == 'GET':
        search = request.GET.get("search")
        category_id = request.GET.get("category_id")
        if search:
            tasks = tasks.filter(title__icontains=search)
        if category_id:
            tasks = tasks.filter(category_id=category_id)

    return render(request, "tasks/task_list.html", context={"tasks": tasks, "form": form})

def task_detail_view(request, task_id):
    task = Task.objects.filter(id=task_id).first()

    if not task:
        return redirect("/tasks/")

    return render(request, "tasks/task_detail.html", context={"task": task})

def task_create_view(request):
    if request.method == 'GET':
        form = CreateTaskForm()
        return render(request, "tasks/task_create.html", context={"form": form})
    
    if request.method == 'POST':
        form = CreateTaskForm(request.POST)
        if form.is_valid():
            title = form.cleaned_data.get("title")
            description = form.cleaned_data.get("description")
            category_name = form.cleaned_data.get("category") 
            if category_name:
                category = Category.objects.create(name=category_name)
            else: 
                category = None

            task = Task.objects.create(title=title, description=description, category=category)
        else: 
            return render(request, "tasks/task_create.html", context={"form": form})
        return redirect('/tasks/')
