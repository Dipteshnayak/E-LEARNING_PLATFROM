# ============================================================
#  apps/courses/models.py
# ============================================================
from django.db import models
from django.utils.text import slugify
from django.conf import settings
import uuid


def generate_certificate_id():
    return f"EDU-{uuid.uuid4().hex[:8].upper()}"


class Category(models.Model):
    """Course category (e.g., Programming, Design, Business)."""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True, default='')
    icon = models.CharField(
        max_length=50, blank=True, default='bi-book',
        help_text='Bootstrap Icon class name, e.g. bi-code-slash'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'categories'
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Course(models.Model):
    """A course created by an instructor."""
    LEVEL_BEGINNER = 'beginner'
    LEVEL_INTERMEDIATE = 'intermediate'
    LEVEL_ADVANCED = 'advanced'
    LEVEL_ALL = 'all'
    LEVEL_CHOICES = [
        (LEVEL_BEGINNER, 'Beginner'),
        (LEVEL_INTERMEDIATE, 'Intermediate'),
        (LEVEL_ADVANCED, 'Advanced'),
        (LEVEL_ALL, 'All Levels'),
    ]

    STATUS_DRAFT = 'draft'
    STATUS_PENDING = 'pending'
    STATUS_PUBLISHED = 'published'
    STATUS_ARCHIVED = 'archived'
    STATUS_CHOICES = [
        (STATUS_DRAFT, 'Draft'),
        (STATUS_PENDING, 'Pending Review'),
        (STATUS_PUBLISHED, 'Published'),
        (STATUS_ARCHIVED, 'Archived'),
    ]

    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='courses_taught',
        limit_choices_to={'role': 'instructor'}
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='courses'
    )
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField()
    short_description = models.CharField(max_length=300, blank=True, default='')
    thumbnail = models.ImageField(
        upload_to='course_thumbnails/',
        blank=True,
        null=True
    )
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default=LEVEL_ALL)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT)
    language = models.CharField(max_length=50, default='English')
    requirements = models.TextField(
        blank=True, default='',
        help_text='Pre-requisites, one per line.'
    )
    what_you_learn = models.TextField(
        blank=True, default='',
        help_text='Learning outcomes, one per line.'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'courses'
        verbose_name = 'Course'
        verbose_name_plural = 'Courses'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            self.slug = base_slug
            counter = 1
            while Course.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                self.slug = f'{base_slug}-{counter}'
                counter += 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    @property
    def is_published(self):
        return self.status == self.STATUS_PUBLISHED

    def get_total_lessons(self):
        return Lesson.objects.filter(module__course=self).count()

    def get_enrolled_count(self):
        return self.enrollments.filter(is_active=True).count()


class Module(models.Model):
    """A section/module within a course."""
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='modules'
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'modules'
        verbose_name = 'Module'
        verbose_name_plural = 'Modules'
        ordering = ['order']
        unique_together = [['course', 'order']]

    def __str__(self):
        return f'{self.course.title} — Module {self.order}: {self.title}'


class Lesson(models.Model):
    """A single lesson inside a module."""
    LESSON_VIDEO = 'video'
    LESSON_TEXT = 'text'
    LESSON_MIXED = 'mixed'
    LESSON_TYPE_CHOICES = [
        (LESSON_VIDEO, 'Video'),
        (LESSON_TEXT, 'Text / Reading'),
        (LESSON_MIXED, 'Mixed'),
    ]

    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        related_name='lessons'
    )
    title = models.CharField(max_length=200)
    lesson_type = models.CharField(
        max_length=10,
        choices=LESSON_TYPE_CHOICES,
        default=LESSON_MIXED
    )
    video_url = models.URLField(
        blank=True, default='',
        help_text='External video URL (YouTube embed, etc.).'
    )
    video_file = models.FileField(
        upload_to='lesson_videos/',
        blank=True,
        null=True,
        help_text='Uploaded video file (optional if URL is provided).'
    )
    content = models.TextField(
        blank=True, default='',
        help_text='Text content / notes for this lesson.'
    )
    duration_minutes = models.PositiveSmallIntegerField(
        default=0,
        help_text='Estimated lesson duration in minutes.'
    )
    order = models.PositiveSmallIntegerField(default=0)
    is_free_preview = models.BooleanField(
        default=False,
        help_text='If True, non-enrolled users can view this lesson.'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'lessons'
        verbose_name = 'Lesson'
        verbose_name_plural = 'Lessons'
        ordering = ['order']

    def __str__(self):
        return f'{self.module.course.title} › {self.module.title} › {self.title}'


class Enrollment(models.Model):
    """Records which student is enrolled in which course."""
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='enrollments',
        limit_choices_to={'role': 'student'}
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'enrollments'
        verbose_name = 'Enrollment'
        verbose_name_plural = 'Enrollments'
        unique_together = [['student', 'course']]
        ordering = ['-enrolled_at']

    def __str__(self):
        return f'{self.student.username} → {self.course.title}'


class Certificate(models.Model):
    """Certificate issued to a student upon completing/passing a course quiz."""
    certificate_id = models.CharField(max_length=32, unique=True, default=generate_certificate_id)
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='certificates'
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='certificates'
    )
    quiz_attempt = models.ForeignKey(
        'quizzes.QuizAttempt',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='certificates'
    )
    score_percentage = models.FloatField(default=100.0)
    issued_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'certificates'
        verbose_name = 'Certificate'
        verbose_name_plural = 'Certificates'
        unique_together = [['student', 'course']]
        ordering = ['-issued_at']

    def __str__(self):
        return f'Certificate {self.certificate_id}: {self.student.username} - {self.course.title}'


