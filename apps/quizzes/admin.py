# ============================================================
#  apps/quizzes/admin.py
# ============================================================
from django.contrib import admin
from .models import Quiz, Question, Option, QuizAttempt, QuizAttemptAnswer


class OptionInline(admin.TabularInline):
    model = Option
    extra = 4
    min_num = 2


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    ordering = ['order']


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'pass_percentage', 'time_limit_minutes', 'is_active']
    list_filter = ['is_active', 'course']
    search_fields = ['title', 'course__title']
    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['text', 'quiz', 'question_type', 'marks', 'order']
    list_filter = ['question_type', 'quiz']
    inlines = [OptionInline]


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ['student', 'quiz', 'score', 'total_marks', 'passed', 'started_at']
    list_filter = ['passed', 'quiz']
    search_fields = ['student__username', 'quiz__title']

