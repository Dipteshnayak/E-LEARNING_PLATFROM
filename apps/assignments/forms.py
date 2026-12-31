# apps/assignments/forms.py
from django import forms
from .models import Assignment, Submission


class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = ['title', 'description', 'attachment', 'max_marks', 'due_date', 'allow_late_submission']
        widgets = {
            'title':       forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'max_marks':   forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'due_date':    forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'allow_late_submission': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ['file', 'text_response']
        widgets = {
            'text_response': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 4,
                'placeholder': 'Optional: add notes or comments about your submission'
            }),
        }

