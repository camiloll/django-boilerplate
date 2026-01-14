from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import ListView

from .forms import TaskForm
from .models import Task


# Create your views here.
class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = "tasks/task_list.html"
    context_object_name = "tasks"

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user).select_related("project")


@login_required
def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST, user=request.user)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            messages.success(request, "Task created.")
            return redirect("tasks:list")
    else:
        form = TaskForm(user=request.user)
    return render(request, "tasks/task_form.html", {"form": form})


@login_required
def complete_task(request, pk):
    if request.method != "POST":
        return redirect("tasks:list")
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    task.completed = True
    task.save(update_fields=["completed"])
    messages.success(request, "Task completed!")
    return redirect("tasks:list")


# TODO (Tasks): Add a "delete" action.
# TODO (Tasks): Add an "uncomplete" action.
#
# Suggested view:
# - delete_task(request, pk): POST-only; delete task instance only if the task is owned by request.user.
# - uncomplete_task(request, pk): POST-only; set task.completed = False for a task owned by request.user.
#
# Where to wire it:
# - URL patterns in tasks/urls.py
# - Button/form in templates/tasks/task_list.html (show it when task.completed is True)


# CHALLENGE (README §9.2 - New routes and actions):
# Add *bulk* task actions here as POST-only, login-protected views.
#
# Suggested views to implement:
# - toggle_all_tasks(request): Toggle all of the current user's tasks complete/incomplete.
# - delete_all_tasks(request): Delete all of the current user's tasks.
# - delete_completed_tasks(request): Delete only the current user's completed tasks.
#
# Where to wire them:
# - URL patterns in tasks/urls.py
# - Buttons/forms in templates/tasks/task_list.html
