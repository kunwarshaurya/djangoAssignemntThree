from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import CustomUserRegistrationForm, TaskForm
from .models import Task


def home_redirect(request):
    """Send users to the right page based on authentication status."""
    if request.user.is_authenticated:
        return redirect("task_list")
    return redirect("login")


def register_view(request):
    """Create a new account and log the user in immediately."""
    if request.user.is_authenticated:
        return redirect("task_list")

    if request.method == "POST":
        form = CustomUserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account was created successfully.")
            return redirect("task_list")
        messages.error(request, "Please fix the errors below and try again.")
    else:
        form = CustomUserRegistrationForm()

    return render(request, "register.html", {"form": form})


def login_view(request):
    """Log a user in using Django's built-in authentication form."""
    if request.user.is_authenticated:
        return redirect("task_list")

    form = AuthenticationForm(request, data=request.POST or None)
    next_url = request.POST.get("next") or request.GET.get("next")

    if request.method == "POST":
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, "You are now logged in.")

            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)
            return redirect("task_list")

        messages.error(request, "Invalid username or password.")

    return render(request, "login.html", {"form": form, "next": next_url})


@login_required
@require_POST
def logout_view(request):
    """Log the current user out."""
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("login")


@login_required
def task_list(request):
    """Show only the tasks that belong to the logged-in user."""
    user_tasks = Task.objects.filter(user=request.user)
    completed_tasks = user_tasks.filter(completed=True).count()
    total_tasks = user_tasks.count()

    context = {
        "tasks": user_tasks,
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": total_tasks - completed_tasks,
    }
    return render(request, "task_list.html", context)


@login_required
def task_create(request):
    """Create a new task for the current user."""
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, "Task created successfully.")
            return redirect("task_list")
        messages.error(request, "Please fix the errors below.")
    else:
        form = TaskForm()

    return render(request, "task_form.html", {"form": form, "form_title": "Add Task"})


@login_required
def task_update(request, pk):
    """Update a task that belongs to the current user."""
    task = get_object_or_404(Task, pk=pk, user=request.user)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, "Task updated successfully.")
            return redirect("task_list")
        messages.error(request, "Please fix the errors below.")
    else:
        form = TaskForm(instance=task)

    return render(request, "task_form.html", {"form": form, "form_title": "Edit Task"})


@login_required
@require_POST
def task_delete(request, pk):
    """Delete a task that belongs to the current user."""
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.delete()
    messages.success(request, "Task deleted successfully.")
    return redirect("task_list")


@login_required
@require_POST
def toggle_task_status(request, pk):
    """Mark a task as completed or incomplete."""
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.completed = not task.completed
    task.save(update_fields=["completed"])

    if task.completed:
        messages.success(request, "Task marked as completed.")
    else:
        messages.success(request, "Task marked as incomplete.")

    return redirect("task_list")
