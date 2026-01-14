from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.views.generic import ListView

from .forms import ProjectForm
from .models import Project

# Create your views here.


class ProjectListView(LoginRequiredMixin, ListView):
    model = Project
    template_name = "projects/project_list.html"
    context_object_name = "projects"

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)


@login_required
def create_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            messages.success(request, "Project created.")
            return redirect("projects:list")
    else:
        form = ProjectForm()
    return render(request, "projects/project_form.html", {"form": form})


# CHALLENGE (Projects): Add project management actions (without implementing here).
#
# Suggested views to add as POST-only, login-protected handlers:
# - delete_project(request, pk): Delete a single project owned by the user.
# - archive_project(request, pk): Mark a project as archived (soft-hide it from lists).
# - unarchive_project(request, pk): Restore an archived project.
#
# Notes / where changes are needed:
# - You likely need a new model field (e.g., Project.archived = models.BooleanField(default=False))
#   and to update ProjectListView.get_queryset() to hide archived projects by default.
# - Wire URLs in projects/urls.py.
# - Add buttons/forms in templates/projects/project_list.html.
# - Consider what to do with tasks under a deleted/archived project.
