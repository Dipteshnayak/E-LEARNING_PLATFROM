# ============================================================
#  apps/assignments/models.py
# ============================================================
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
import os


def validate_submission_file(value):
    """Allow PDF, Word, zip, and plain text submissions."""
    allowed = ['pdf', 'doc', 'docx', 'txt', 'zip', 'py', 'java', 'js', 'html', 'css']
    ext = os.path.splitext(value.name)[1].lstrip('.').lower()
    if ext not in allowed:
        raise ValidationError(
            f'".{ext}" is not an allowed submission file type. '
            f'Allowed: {", ".join(allowed)}'
        )


from django.core.exceptions import ValidationError


class Assignment(models.Model):
    """An assignment posted for a course."""
    course = models.ForeignKey(
        'courses.Course',
        on_delete=models.CASCADE,
        related_name='assignments'
    )
    title = models.CharField(max_length=200)
    description = models.TextField(help_text='Full instructions for the assignment.')
    attachment = models.FileField(
        upload_to='assignment_attachments/',
        blank=True,
        null=True,
        help_text='Optional file attachment (rubric, starter code, etc.)'
    )
    max_marks = models.PositiveSmallIntegerField(
        default=100,
        validators=[MinValueValidator(1)]
    )
    due_date = models.DateTimeField(null=True, blank=True)
    allow_late_submission = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'assignments'
        verbose_name = 'Assignment'
        verbose_name_plural = 'Assignments'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.course.title} — {self.title}'


class Submission(models.Model):
    """A student submission for an assignment."""
    STATUS_PENDING = 'pending'
    STATUS_SUBMITTED = 'submitted'
    STATUS_GRADED = 'graded'
    STATUS_RETURNED = 'returned'
    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending'),
        (STATUS_SUBMITTED, 'Submitted'),
        (STATUS_GRADED, 'Graded'),
        (STATUS_RETURNED, 'Returned for Revision'),
    ]

    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name='submissions'
    )
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='submissions',
        limit_choices_to={'role': 'student'}
    )
    file = models.FileField(
        upload_to='submissions/',
        validators=[validate_submission_file]
    )
    text_response = models.TextField(
        blank=True,
        default='',
        help_text='Optional text response alongside the file.'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_SUBMITTED
    )
    marks_obtained = models.PositiveSmallIntegerField(null=True, blank=True)
    instructor_feedback = models.TextField(blank=True, default='')
    submitted_at = models.DateTimeField(auto_now_add=True)
    graded_at = models.DateTimeField(null=True, blank=True)
    is_late = models.BooleanField(default=False)

    class Meta:
        db_table = 'submissions'
        verbose_name = 'Submission'
        verbose_name_plural = 'Submissions'
        unique_together = [['assignment', 'student']]
        ordering = ['-submitted_at']

    def __str__(self):
        return f'{self.student.username} → {self.assignment.title}'

