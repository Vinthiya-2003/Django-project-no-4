from django import forms
from .models import Task

# ModelForm for task creation
class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date', 'is_completed']

# Manual HTML form will be done in template
