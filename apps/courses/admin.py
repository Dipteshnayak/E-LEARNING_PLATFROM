# ============================================================
#  apps/courses/admin.py
# ============================================================
from django.contrib import admin
from .models import Category, Course, Module, Lesson, Enrollment, Certificate


class ModuleInline(admin.TabularInline):
    model = Module
    extra = 0
    ordering = ['order']


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0
    ordering = ['order']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'instructor', 'category', 'level', 'status', 'created_at']
    list_filter = ['status', 'level', 'category']
    search_fields = ['title', 'instructor__username']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ModuleInline]
    ordering = ['-created_at']


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'order']
    list_filter = ['course']
    inlines = [LessonInline]


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'module', 'lesson_type', 'order', 'is_free_preview']
    list_filter = ['lesson_type', 'is_free_preview']
    search_fields = ['title']


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'enrolled_at', 'is_active']
    list_filter = ['is_active']
    search_fields = ['student__username', 'course__title']


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ['certificate_id', 'student', 'course', 'score_percentage', 'issued_at']
    list_filter = ['course', 'issued_at']
    search_fields = ['certificate_id', 'student__username', 'student__email', 'course__title']
    readonly_fields = ['certificate_id', 'issued_at']


