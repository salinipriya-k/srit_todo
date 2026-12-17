
from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'completed']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter your task title'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-input',
                'placeholder': 'Describe your task...',
                'rows': 4
            }),

            'completed': forms.CheckboxInput(attrs={
                'class': 'task-checkbox'
            }),
        }
