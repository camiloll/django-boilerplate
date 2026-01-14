from django.urls import path

from .views import ProjectListView, create_project

app_name = "projects"

urlpatterns = [
    path("", ProjectListView.as_view(), name="list"),
    path("new/", create_project, name="create"),

    # CHALLENGE (Projects): Add project action endpoints.
    # These should be POST-only and CSRF-protected.
    #
    # path("<int:pk>/delete/", delete_project, name="delete"),
    # path("<int:pk>/archive/", archive_project, name="archive"),
    # path("<int:pk>/unarchive/", unarchive_project, name="unarchive"),
]
