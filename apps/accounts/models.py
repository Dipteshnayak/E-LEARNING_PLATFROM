# ============================================================
#  apps/accounts/models.py
# ============================================================
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import RegexValidator


class User(AbstractUser):
    """
    Custom user model with role-based access control.
    Roles: student | instructor | admin
    """
    ROLE_STUDENT = 'student'
    ROLE_INSTRUCTOR = 'instructor'
    ROLE_ADMIN = 'admin'
    ROLE_CHOICES = [
        (ROLE_STUDENT, 'Student'),
        (ROLE_INSTRUCTOR, 'Instructor'),
        (ROLE_ADMIN, 'Administrator'),
    ]

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_STUDENT)
    firebase_uid = models.CharField(
        max_length=128, blank=True, null=True, unique=True,
        help_text='Firebase UID for Google Sign-In users'
    )
    avatar_url = models.URLField(
        blank=True, null=True,
        help_text='Profile picture URL from Google'
    )
    is_approved = models.BooleanField(
        default=True,
        help_text='Instructors require admin approval before they can publish courses.'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Use email as the login identifier
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', 'role']

    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        return f'{self.username} ({self.get_role_display()})'

    @property
    def is_student(self):
        return self.role == self.ROLE_STUDENT

    @property
    def is_instructor(self):
        return self.role == self.ROLE_INSTRUCTOR

    @property
    def is_platform_admin(self):
        return self.role == self.ROLE_ADMIN


class StudentProfile(models.Model):
    """Extended profile for students."""
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='student_profile',
        limit_choices_to={'role': User.ROLE_STUDENT}
    )
    bio = models.TextField(blank=True, default='')
    avatar = models.ImageField(
        upload_to='avatars/students/',
        blank=True,
        null=True
    )
    date_of_birth = models.DateField(blank=True, null=True)
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Phone number must be in format: '+999999999'. Up to 15 digits."
    )
    phone_number = models.CharField(
        validators=[phone_regex], max_length=17, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'student_profiles'
        verbose_name = 'Student Profile'
        verbose_name_plural = 'Student Profiles'

    def __str__(self):
        return f'StudentProfile: {self.user.username}'


class InstructorProfile(models.Model):
    """Extended profile for instructors."""
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='instructor_profile',
        limit_choices_to={'role': User.ROLE_INSTRUCTOR}
    )
    bio = models.TextField(blank=True, default='')
    expertise = models.CharField(max_length=255, blank=True, default='')
    avatar = models.ImageField(
        upload_to='avatars/instructors/',
        blank=True,
        null=True
    )
    website = models.URLField(blank=True, default='')
    linkedin = models.URLField(blank=True, default='')
    years_of_experience = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'instructor_profiles'
        verbose_name = 'Instructor Profile'
        verbose_name_plural = 'Instructor Profiles'

    def __str__(self):
        return f'InstructorProfile: {self.user.username}'

