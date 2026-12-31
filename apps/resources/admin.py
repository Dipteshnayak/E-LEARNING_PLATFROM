# apps/resources/admin.py
from django.contrib import admin
from .models import LearningResource


@admin.register(LearningResource)
class LearningResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'lesson', 'resource_type', 'is_downloadable', 'order']
    list_filter = ['resource_type', 'is_downloadable']
    search_fields = ['title', 'lesson__title']

