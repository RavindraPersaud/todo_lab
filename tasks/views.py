from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TodoForm
from .models import Todo


def signup(request):
    if request.user.is_authenticated:
        return redirect("tasks:task_list")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("tasks:task_list")
    else:
        form = UserCreationForm()

    return render(request, "registration/signup.html", {"form": form})


# READ: list the current user's tasks.
@login_required
def task_list(request):
    tasks = Todo.objects.filter(owner=request.user)
    # Pass the tasks to the template as "tasks".
    return render(request, "tasks/task_list.html", {"tasks": tasks})


# READ: show one task. pk comes from <int:pk> in the URL.
@login_required
def task_detail(request, pk):
    task = get_object_or_404(Todo, pk=pk, owner=request.user)
    return render(request, "tasks/task_detail.html", {"task": task})


# CREATE: GET shows an empty form, POST validates and saves a new task.
@login_required
def task_create(request):
    if request.method == "POST":
        # Bind the submitted data to the form.
        form = TodoForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            # Post/Redirect/Get: redirecting stops a page refresh from resubmitting the form.
            return redirect("tasks:task_detail", pk=task.pk)
    else:
        # GET request: empty form.
        form = TodoForm()
    # Reached on GET, or on POST when the form is invalid.
    # An invalid form keeps the user's input and its error messages.
    return render(request, "tasks/task_form.html", {"form": form, "page_title": "New task"})


# UPDATE: GET shows the form filled with current values, POST saves the changes.
@login_required
def task_update(request, pk):
    task = get_object_or_404(Todo, pk=pk, owner=request.user)
    if request.method == "POST":
        # instance=task binds the data to the existing row,
        # so save() runs an UPDATE instead of creating a duplicate.
        form = TodoForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("tasks:task_detail", pk=task.pk)
    else:
        # GET request: prefill the form with the task's current values.
        form = TodoForm(instance=task)
    # "task" is passed so the template knows this is an edit (used by the Cancel link).
    return render(request, "tasks/task_form.html",
                  {"form": form, "task": task, "page_title": "Edit task"})


# DELETE: GET only shows a confirmation page, POST actually deletes.
@login_required
def task_delete(request, pk):
    task = get_object_or_404(Todo, pk=pk, owner=request.user)
    if request.method == "POST":
        # DELETE only this one row.
        task.delete()
        # Back to the list, since the detail page no longer exists.
        return redirect("tasks:task_list")
    # GET request: display the confirmation page without removing anything.
    return render(request, "tasks/task_confirm_delete.html", {"task": task})
