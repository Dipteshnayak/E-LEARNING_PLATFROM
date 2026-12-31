# ============================================================
#  apps/courses/forms.py
# ============================================================
from django import forms
from .models import Course, Module, Lesson, Category


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = [
            'title', 'category', 'level', 'language',
            'short_description', 'description',
            'requirements', 'what_you_learn', 'thumbnail',
        ]
        widgets = {
            'title':             forms.TextInput(attrs={'placeholder': 'e.g. Complete Python Bootcamp'}),
            'short_description': forms.TextInput(attrs={'placeholder': 'One-line summary (shown in cards)'}),
            'description':       forms.Textarea(attrs={'rows': 5, 'placeholder': 'Full course description...'}),
            'requirements':      forms.Textarea(attrs={'rows': 3, 'placeholder': 'One prerequisite per line'}),
            'what_you_learn':    forms.Textarea(attrs={'rows': 3, 'placeholder': 'One learning outcome per line'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.all()
        self.fields['category'].empty_label = '-- Select Category --'
        for field in self.fields.values():
            if not isinstance(field.widget, forms.FileInput):
                field.widget.attrs.setdefault('class', 'form-control')
        self.fields['category'].widget.attrs['class'] = 'form-select'
        self.fields['level'].widget.attrs['class'] = 'form-select'


class ModuleForm(forms.ModelForm):
    class Meta:
        model = Module
        fields = ['title', 'description']
        widgets = {
            'title':       forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Module title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2,
                                                  'placeholder': 'Brief description (optional)'}),
        }


class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = [
            'title', 'lesson_type', 'video_url', 'video_file',
            'content', 'duration_minutes', 'is_free_preview',
        ]
        widgets = {
            'title':            forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Lesson title'}),
            'lesson_type':      forms.Select(attrs={'class': 'form-select'}),
            'video_url':        forms.URLInput(attrs={'class': 'form-control',
                                                      'placeholder': 'https://youtube.com/embed/...'}),
            'content':          forms.Textarea(attrs={'class': 'form-control', 'rows': 5,
                                                      'placeholder': 'Lesson text / notes (supports plain text)'}),
            'duration_minutes': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'is_free_preview':  forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

