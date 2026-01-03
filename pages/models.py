from django.db import models
from datetime import date
from django.urls import reverse


STATUS_CHOICES = [
        ('todo', 'To Do'),
        ('progress', 'In Progress'),
        ('done', 'Done'),
    ]

class Project(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def get_absolute_url(self):
        return reverse('project_detail', kwargs={'pk': self.pk})

class Task(models.Model):
    title = models.CharField(max_length=100)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='todo')
    due_date = models.DateField(default=date.today)
    created_at = models.DateTimeField(auto_now_add=True)

    def get_absolute_url(self):
        return reverse('project_detail', kwargs={'pk': self.project.pk})
    
    @property
    def status_options(self):
        """Helper to access STATUS_CHOICES in templates"""
        return STATUS_CHOICES