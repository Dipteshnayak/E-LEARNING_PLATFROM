# apps/quizzes/forms.py
from django import forms
from .models import Quiz


class QuizForm(forms.ModelForm):
    class Meta:
        model = Quiz
        fields = ['title', 'description', 'pass_percentage', 'time_limit_minutes', 'max_attempts', 'shuffle_questions']
        widgets = {
            'title':              forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Quiz title'}),
            'description':        forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'pass_percentage':    forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 100}),
            'time_limit_minutes': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'max_attempts':       forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'shuffle_questions':  forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class AttemptForm(forms.Form):
    """Dynamically built per quiz — not used directly."""
    pass


QuestionFormSet = None  # Placeholder; inline formsets added in Phase 5 extended

