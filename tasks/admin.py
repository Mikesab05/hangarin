from django.contrib import admin
from .models import Task, Category, Priority, Note


class NoteInline(admin.TabularInline):
    model = Note
    extra = 1


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "priority", "category", "deadline")
    search_fields = ("title", "description")
    list_filter = ("status", "priority")
    inlines = [NoteInline]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Priority)
class PriorityAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ("task", "content", "created_at")
    search_fields = ("content",)
