# ============================================================
#  apps/resources/models.py
# ============================================================
from django.db import models
from django.core.exceptions import ValidationError
import os


ALLOWED_EXTENSIONS = {
    'video': ['mp4', 'webm', 'ogg', 'mkv'],
    'document': ['pdf', 'doc', 'docx', 'ppt', 'pptx', 'txt'],
    'image': ['jpg', 'jpeg', 'png', 'gif', 'webp'],
    'other': [],  # any extension allowed
}


def validate_resource_file(value):
    """Validate uploaded resource file extension."""
    ext = os.path.splitext(value.name)[1].lstrip('.').lower()
    all_allowed = (
        ALLOWED_EXTENSIONS['video'] +
        ALLOWED_EXTENSIONS['document'] +
        ALLOWED_EXTENSIONS['image']
    )
    if ext and ext not in all_allowed:
        raise ValidationError(
            f'File type ".{ext}" is not permitted. '
            f'Allowed: {", ".join(all_allowed)}'
        )


class LearningResource(models.Model):
    """Supplementary files attached to a Lesson."""
    TYPE_VIDEO = 'video'
    TYPE_DOCUMENT = 'document'
    TYPE_IMAGE = 'image'
    TYPE_LINK = 'link'
    TYPE_OTHER = 'other'
    TYPE_CHOICES = [
        (TYPE_VIDEO, 'Video'),
        (TYPE_DOCUMENT, 'Document'),
        (TYPE_IMAGE, 'Image'),
        (TYPE_LINK, 'External Link'),
        (TYPE_OTHER, 'Other'),
    ]

    lesson = models.ForeignKey(
        'courses.Lesson',
        on_delete=models.CASCADE,
        related_name='resources'
    )
    title = models.CharField(max_length=200)
    resource_type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default=TYPE_DOCUMENT
    )
    file = models.FileField(
        upload_to='learning_resources/',
        blank=True,
        null=True,
        validators=[validate_resource_file]
    )
    external_url = models.URLField(
        blank=True,
        default='',
        help_text='For external link resources.'
    )
    description = models.TextField(blank=True, default='')
    is_downloadable = models.BooleanField(
        default=True,
        help_text='Whether students can download this resource.'
    )
    order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'learning_resources'
        verbose_name = 'Learning Resource'
        verbose_name_plural = 'Learning Resources'
        ordering = ['order']

    def __str__(self):
        return f'{self.lesson.title} — {self.title}'

    def clean(self):
        """Ensure either file or external URL is provided for link type."""
        if self.resource_type == self.TYPE_LINK and not self.external_url:
            raise ValidationError(
                'External URL is required for link-type resources.'
            )
        if self.resource_type != self.TYPE_LINK and not self.file:
            raise ValidationError(
                f'A file must be uploaded for {self.get_resource_type_display()} resources.'
            )

