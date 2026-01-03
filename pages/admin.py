from django.contrib import admin

from pages.models import Project, Task

class TaskInline(admin.TabularInline):
    model = Task
    extra = 1 

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    inlines = [TaskInline] 