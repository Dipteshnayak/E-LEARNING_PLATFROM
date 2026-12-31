# ============================================================
#  apps/quizzes/models.py
# ============================================================
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator


class Quiz(models.Model):
    """A quiz associated with a course."""
    course = models.ForeignKey(
        'courses.Course',
        on_delete=models.CASCADE,
        related_name='quizzes'
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    pass_percentage = models.PositiveSmallIntegerField(
        default=50,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        help_text='Minimum score percentage to pass the quiz.'
    )
    time_limit_minutes = models.PositiveSmallIntegerField(
        default=0,
        help_text='Time limit in minutes. 0 means no limit.'
    )
    max_attempts = models.PositiveSmallIntegerField(
        default=0,
        help_text='Maximum attempts allowed. 0 means unlimited.'
    )
    is_active = models.BooleanField(default=True)
    shuffle_questions = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'quizzes'
        verbose_name = 'Quiz'
        verbose_name_plural = 'Quizzes'
        ordering = ['created_at']

    def __str__(self):
        return f'{self.course.title} — Quiz: {self.title}'

    def get_total_marks(self):
        return self.questions.aggregate(
            total=models.Sum('marks')
        )['total'] or 0


class Question(models.Model):
    """A question belonging to a quiz."""
    TYPE_MCQ = 'mcq'        # Multiple choice, one correct
    TYPE_MSQ = 'msq'        # Multiple select, many correct
    TYPE_TRUE_FALSE = 'tf'  # True / False
    QUESTION_TYPE_CHOICES = [
        (TYPE_MCQ, 'Multiple Choice (single correct)'),
        (TYPE_MSQ, 'Multiple Select (multiple correct)'),
        (TYPE_TRUE_FALSE, 'True / False'),
    ]

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name='questions'
    )
    text = models.TextField(help_text='The question text.')
    question_type = models.CharField(
        max_length=5,
        choices=QUESTION_TYPE_CHOICES,
        default=TYPE_MCQ
    )
    marks = models.PositiveSmallIntegerField(
        default=1,
        validators=[MinValueValidator(1)]
    )
    explanation = models.TextField(
        blank=True, default='',
        help_text='Explanation shown after the student answers.'
    )
    order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'questions'
        verbose_name = 'Question'
        verbose_name_plural = 'Questions'
        ordering = ['order']

    def __str__(self):
        return f'Q{self.order}: {self.text[:60]}'


class Option(models.Model):
    """An answer option for a question."""
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name='options'
    )
    text = models.CharField(max_length=500)
    is_correct = models.BooleanField(default=False)

    class Meta:
        db_table = 'options'
        verbose_name = 'Option'
        verbose_name_plural = 'Options'

    def __str__(self):
        marker = '✓' if self.is_correct else '✗'
        return f'{marker} {self.text[:60]}'


class QuizAttempt(models.Model):
    """Records one student attempt at a quiz."""
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='quiz_attempts',
        limit_choices_to={'role': 'student'}
    )
    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name='attempts'
    )
    score = models.PositiveSmallIntegerField(default=0)
    total_marks = models.PositiveSmallIntegerField(default=0)
    passed = models.BooleanField(default=False)
    started_at = models.DateTimeField(auto_now_add=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    attempt_number = models.PositiveSmallIntegerField(default=1)

    class Meta:
        db_table = 'quiz_attempts'
        verbose_name = 'Quiz Attempt'
        verbose_name_plural = 'Quiz Attempts'
        ordering = ['-started_at']

    def __str__(self):
        return (
            f'{self.student.username} — {self.quiz.title} '
            f'(Attempt #{self.attempt_number}): {self.score}/{self.total_marks}'
        )

    @property
    def score_percentage(self):
        if self.total_marks == 0:
            return 0
        return round((self.score / self.total_marks) * 100, 1)


class QuizAttemptAnswer(models.Model):
    """Records which options the student selected for each question."""
    attempt = models.ForeignKey(
        QuizAttempt,
        on_delete=models.CASCADE,
        related_name='answers'
    )
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name='attempt_answers'
    )
    selected_options = models.ManyToManyField(
        Option,
        blank=True,
        related_name='selected_in_answers'
    )
    is_correct = models.BooleanField(default=False)
    marks_awarded = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = 'quiz_attempt_answers'
        verbose_name = 'Quiz Attempt Answer'
        verbose_name_plural = 'Quiz Attempt Answers'
        unique_together = [['attempt', 'question']]

    def __str__(self):
        return f'Attempt {self.attempt.id} — Q: {self.question.text[:40]}'

