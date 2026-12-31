# ============================================================
#  apps/accounts/admin.py
# ============================================================
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, StudentProfile, InstructorProfile


class StudentProfileInline(admin.StackedInline):
    model = StudentProfile
    can_delete = False
    verbose_name_plural = 'Student Profile'
    fk_name = 'user'


class InstructorProfileInline(admin.StackedInline):
    model = InstructorProfile
    can_delete = False
    verbose_name_plural = 'Instructor Profile'
    fk_name = 'user'


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'email', 'role', 'is_approved', 'is_active', 'date_joined']
    list_filter = ['role', 'is_approved', 'is_active']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    ordering = ['-date_joined']

    fieldsets = BaseUserAdmin.fieldsets + (
        ('Platform Role', {
            'fields': ('role', 'is_approved'),
        }),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Platform Role', {
            'fields': ('email', 'role', 'is_approved'),
        }),
    )

    def get_inlines(self, request, obj=None):
        if obj:
            if obj.role == User.ROLE_STUDENT:
                return [StudentProfileInline]
            elif obj.role == User.ROLE_INSTRUCTOR:
                return [InstructorProfileInline]
        return []


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone_number', 'date_of_birth']
    search_fields = ['user__username', 'user__email']


@admin.register(InstructorProfile)
class InstructorProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'expertise', 'years_of_experience']
    search_fields = ['user__username', 'user__email', 'expertise']

