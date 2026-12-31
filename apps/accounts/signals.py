# ============================================================
#  apps/accounts/signals.py
#  Auto-create StudentProfile / InstructorProfile on user creation
# ============================================================
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, StudentProfile, InstructorProfile


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Create the appropriate profile when a new User is saved."""
    if created:
        if instance.role == User.ROLE_STUDENT:
            StudentProfile.objects.get_or_create(user=instance)
        elif instance.role == User.ROLE_INSTRUCTOR:
            InstructorProfile.objects.get_or_create(user=instance)

