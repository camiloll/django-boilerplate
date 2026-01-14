from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_filter = ("completed", "project")
    list_display = ("title", "owner", "project", "completed", "created_at")
    search_fields = ("title", "owner__username", "project__name")
