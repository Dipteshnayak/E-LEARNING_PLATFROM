# ============================================================
#  apps/progress/models.py
# ============================================================
from django.db import models
from django.conf import settings


class Progress(models.Model):
    """
    Tracks whether a student has completed each lesson.
    One row per (student, lesson) pair.
    """
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='progress_records',
        limit_choices_to={'role': 'student'}
    )
    lesson = models.ForeignKey(
        'courses.Lesson',
        on_delete=models.CASCADE,
        related_name='progress_records'
    )
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'progress'
        verbose_name = 'Progress'
        verbose_name_plural = 'Progress Records'
        unique_together = [['student', 'lesson']]
        ordering = ['-updated_at']

    def __str__(self):
        status = '✓' if self.completed else '○'
        return f'{status} {self.student.username} — {self.lesson.title}'

    @classmethod
    def get_course_completion(cls, student, course):
        """
        Returns completion percentage (0–100) for a student in a course.
        """
        from apps.courses.models import Lesson
        total = Lesson.objects.filter(module__course=course).count()
        if total == 0:
            return 0
        completed = cls.objects.filter(
            student=student,
            lesson__module__course=course,
            completed=True
        ).count()
        return round((completed / total) * 100)

