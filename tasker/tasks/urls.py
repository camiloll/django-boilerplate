from django.urls import path

from .views import TaskListView, complete_task, create_task

app_name = "tasks"

urlpatterns = [
    path("", TaskListView.as_view(), name="list"),
    path("new/", create_task, name="create"),
    path("<int:pk>/complete/", complete_task, name="complete"),

    # TODO (Tasks): Add an endpoint to mark a task incomplete.
    # path("<int:pk>/delete/", delete_task, name="delete"),
    # path("<int:pk>/uncomplete/", uncomplete_task, name="uncomplete"),

    # CHALLENGE (README §9.2): Add bulk-action endpoints.
    # These should be POST-only and CSRF-protected.
    #
    # path("toggle-all/", toggle_all_tasks, name="toggle_all"),
    # path("delete-all/", delete_all_tasks, name="delete_all"),
    # path("delete-completed/", delete_completed_tasks, name="delete_completed"),
]
