from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from pages.models import Project, Task
from pages.form import ProjectForm, TaskForm
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from pages.models import STATUS_CHOICES


class ProjectCreateView(CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'project_form.html'
    context_object_name = 'create_project'
    
class HomeView(ListView):
    model = Project
    form_class = ProjectForm
    template_name = 'home.html'
    context_object_name = 'projects'

class ProjectDetailView(DetailView):
    model = Project
    template_name = 'project_detail.html'
    context_object_name = 'project'
    
    def get_queryset(self):
        return Project.objects.prefetch_related('task_set')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['STATUS_CHOICES'] = STATUS_CHOICES
        return context

class EditProjectView(UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'edit_project.html'
    context_object_name = 'edit_project'

class DeleteProjectView(DeleteView):
    model = Project
    template_name = 'delete_project.html'
    context_object_name = 'project'
    success_url = reverse_lazy('home')

class TaskListView(ListView):
    model = Task
    template_name = 'task_list.html'
    context_object_name = 'tasks'
    
    def get_queryset(self):
        return Task.objects.select_related('project')

class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'task_form.html'
    context_object_name = 'create_task'

    def form_valid(self, form):
        project = get_object_or_404(Project, pk=self.kwargs['project_id'])
        form.instance.project = project
        return super().form_valid(form)

    def get_success_url(self):
        return self.object.project.get_absolute_url()

class TaskEditView(UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'edit_task.html'
    context_object_name = 'edit_task'

class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'delete_task.html'
    context_object_name = 'delete_task'

    def get_success_url(self):
        return reverse_lazy('project_detail', kwargs={'pk': self.object.project.pk})