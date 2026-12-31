 
 # ============================================================
#  apps/accounts/views.py
# ============================================================
import json
import logging

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .models import User, StudentProfile, InstructorProfile
from .forms import (
    StudentRegistrationForm, InstructorRegistrationForm,
    LoginForm, StudentProfileForm, InstructorProfileForm,
    ChangePasswordForm,
)

logger = logging.getLogger(__name__)


# ── Home / Landing ──────────────────────────────────────────
def home(request):
    from apps.courses.models import Category, Course
    featured_courses = Course.objects.filter(
        status=Course.STATUS_PUBLISHED
    ).select_related('instructor', 'category')[:6]

    categories = Category.objects.annotate(
        course_count=Count('courses')
    ).filter(course_count__gt=0)[:8]

    context = {
        'featured_courses': featured_courses,
        'categories': categories,
        'total_courses':     Course.objects.filter(status=Course.STATUS_PUBLISHED).count(),
        'total_students':    User.objects.filter(role=User.ROLE_STUDENT).count(),
        'total_instructors': User.objects.filter(role=User.ROLE_INSTRUCTOR).count(),
        'total_categories':  Category.objects.count(),
        'steps': [
            {'number': '1', 'icon': '🔍', 'title': 'Browse Courses',
             'desc': 'Explore hundreds of courses across all categories.'},
            {'number': '2', 'icon': '📚', 'title': 'Enroll & Learn',
             'desc': 'Enroll in a course and access lessons, videos, and resources.'},
            {'number': '3', 'icon': '🏆', 'title': 'Take Quizzes',
             'desc': 'Test your knowledge and track your learning progress.'},
        ],
    }
    return render(request, 'home.html', context)


# ── Registration ─────────────────────────────────────────────
def register(request):
    """Show registration type selection page."""
    return render(request, 'accounts/register_choose.html')


def register_student(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to EduLearn, {user.first_name}! Start exploring courses.')
            return redirect('accounts:dashboard')
    else:
        form = StudentRegistrationForm()
    return render(request, 'accounts/register_student.html', {'form': form})


def register_instructor(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    if request.method == 'POST':
        form = InstructorRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.info(request, 'Your instructor account has been created! You can now start building courses.')
            return redirect('accounts:dashboard')
    else:
        form = InstructorRegistrationForm()
    return render(request, 'accounts/register_instructor.html', {'form': form})


# ── Login / Logout ───────────────────────────────────────────
def user_login(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    next_url = request.GET.get('next', '').strip() or request.POST.get('next', '').strip()
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                if next_url and next_url.startswith('/'):
                    return redirect(next_url)
                return redirect('accounts:dashboard')
            else:
                messages.error(request, 'Invalid email/username or password. Please try again.')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form, 'next_url': next_url})


def user_logout(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, 'You have been logged out successfully.')
    return redirect('accounts:home')


# ── Dashboard ────────────────────────────────────────────────
@login_required
def dashboard(request):
    user = request.user
    if user.role == User.ROLE_STUDENT:
        return _student_dashboard(request)
    elif user.role == User.ROLE_INSTRUCTOR:
        return _instructor_dashboard(request)
    else:
        return _admin_dashboard(request)


def _student_dashboard(request):
    from apps.courses.models import Enrollment, Certificate
    from apps.progress.models import Progress

    enrollments = Enrollment.objects.filter(
        student=request.user, is_active=True
    ).select_related('course', 'course__instructor', 'course__category')

    # Compute progress for each enrolled course
    enrolled_with_progress = []
    for enr in enrollments:
        pct = Progress.get_course_completion(request.user, enr.course)
        enrolled_with_progress.append({'enrollment': enr, 'progress': pct})

    # Fetch certificates
    certificates = Certificate.objects.filter(
        student=request.user
    ).select_related('course', 'course__instructor')

    context = {
        'enrolled_with_progress': enrolled_with_progress,
        'total_enrolled': enrollments.count(),
        'completed_courses': sum(1 for e in enrolled_with_progress if e['progress'] == 100),
        'certificates': certificates,
    }
    return render(request, 'accounts/dashboard_student.html', context)


def _instructor_dashboard(request):
    from apps.courses.models import Course, Enrollment
    courses = Course.objects.filter(
        instructor=request.user
    ).annotate(enrolled_count=Count('enrollments'))

    context = {
        'courses': courses,
        'total_courses': courses.count(),
        'total_students': sum(c.enrolled_count for c in courses),
        'published_courses': courses.filter(status=Course.STATUS_PUBLISHED).count(),
    }
    return render(request, 'accounts/dashboard_instructor.html', context)


def _admin_dashboard(request):
    from apps.courses.models import Course, Enrollment
    context = {
        'total_users':       User.objects.count(),
        'total_students':    User.objects.filter(role=User.ROLE_STUDENT).count(),
        'total_instructors': User.objects.filter(role=User.ROLE_INSTRUCTOR).count(),
        'total_courses':     Course.objects.count(),
        'pending_courses':   Course.objects.filter(status=Course.STATUS_PENDING).count(),
        'total_enrollments': Enrollment.objects.count(),
        'recent_users':      User.objects.order_by('-date_joined')[:10],
        'recent_courses':    Course.objects.order_by('-created_at')[:10],
    }
    return render(request, 'accounts/dashboard_admin.html', context)


# ── Profile ──────────────────────────────────────────────────
@login_required
def profile(request):
    user = request.user
    if request.method == 'POST':
        # Determine which form to use
        if user.role == User.ROLE_STUDENT:
            profile_obj, _ = StudentProfile.objects.get_or_create(user=user)
            form = StudentProfileForm(request.POST, request.FILES, instance=profile_obj,
                                      user=user)
        elif user.role == User.ROLE_INSTRUCTOR:
            profile_obj, _ = InstructorProfile.objects.get_or_create(user=user)
            form = InstructorProfileForm(request.POST, request.FILES, instance=profile_obj,
                                         user=user)
        else:
            messages.info(request, 'Admin profile is managed in the Django admin panel.')
            return redirect('accounts:profile')

        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('accounts:profile')
    else:
        if user.role == User.ROLE_STUDENT:
            profile_obj, _ = StudentProfile.objects.get_or_create(user=user)
            form = StudentProfileForm(instance=profile_obj, user=user)
        elif user.role == User.ROLE_INSTRUCTOR:
            profile_obj, _ = InstructorProfile.objects.get_or_create(user=user)
            form = InstructorProfileForm(instance=profile_obj, user=user)
        else:
            form = None

    return render(request, 'accounts/profile.html', {'form': form})


# ── Password Change ──────────────────────────────────────────
@login_required
def change_password(request):
    if request.method == 'POST':
        form = ChangePasswordForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password changed successfully!')
            return redirect('accounts:profile')
    else:
        form = ChangePasswordForm(request.user)
    return render(request, 'accounts/change_password.html', {'form': form})


# ── Firebase Google Sign-In ───────────────────────────────────
@csrf_exempt
@require_POST
def firebase_auth(request):
    """
    Receives a Firebase ID token from the browser.
    Verifies it, then creates or retrieves the Django user and
    establishes a Django session (logs them in).

    POST body (JSON):
        { "idToken": "<firebase-id-token>", "role": "student"|"instructor" }

    Returns JSON:
        { "success": true, "redirect": "/dashboard/" }
        { "success": false, "error": "..." }
    """
    try:
        from firebase_admin import auth as firebase_auth_sdk
        from .firebase_init import get_firebase_app

        get_firebase_app()   # ensure Firebase is initialised

        data = json.loads(request.body)
        id_token = data.get('idToken', '').strip()
        requested_role = data.get('role', User.ROLE_STUDENT)

        if requested_role not in (User.ROLE_STUDENT, User.ROLE_INSTRUCTOR):
            requested_role = User.ROLE_STUDENT

        if not id_token:
            return JsonResponse({'success': False, 'error': 'No ID token provided.'}, status=400)

        # Verify the token with Firebase
        decoded = firebase_auth_sdk.verify_id_token(id_token)
        uid = decoded['uid']
        email = decoded.get('email', '')
        name = decoded.get('name', '')
        picture = decoded.get('picture', '')

        # --- Find or create the Django User ---
        user = None

        # 1. Try matching by firebase_uid (returning user)
        try:
            user = User.objects.get(firebase_uid=uid)
        except User.DoesNotExist:
            pass

        # 2. Try matching by email (existing account without firebase_uid)
        if user is None and email:
            try:
                user = User.objects.get(email=email)
                user.firebase_uid = uid
                user.save(update_fields=['firebase_uid'])
            except User.DoesNotExist:
                pass

        # 3. Brand new user — create one
        if user is None:
            # Build a unique username from email prefix
            base_username = email.split('@')[0] if email else uid[:20]
            username = base_username
            counter = 1
            while User.objects.filter(username=username).exists():
                username = f'{base_username}{counter}'
                counter += 1

            first_name, _, last_name = (name.partition(' ') if name else ('', '', ''))

            user = User.objects.create_user(
                username=username,
                email=email,
                first_name=first_name,
                last_name=last_name,
                password=None,          # No password for Google users
                role=requested_role,
                firebase_uid=uid,
                avatar_url=picture,
            )
            # Ensure profiles exist
            if requested_role == User.ROLE_STUDENT:
                StudentProfile.objects.get_or_create(user=user)
            elif requested_role == User.ROLE_INSTRUCTOR:
                InstructorProfile.objects.get_or_create(user=user)

        # Keep avatar in sync with Google profile
        if picture and user.avatar_url != picture:
            user.avatar_url = picture
            user.save(update_fields=['avatar_url'])

        # Log the user in via Django session
        login(request, user, backend='apps.accounts.backends.EmailOrUsernameModelBackend')
        request.session.modified = True
        logger.info('Firebase login: uid=%s email=%s role=%s', uid, email, user.role)

        # Respect the ?next= parameter (safe URL only — must start with /)
        next_url = data.get('next', '').strip()
        if not next_url or not next_url.startswith('/'):
            next_url = '/dashboard/'

        return JsonResponse({'success': True, 'redirect': next_url})

    except Exception as exc:
        logger.exception('Firebase auth failed')
        return JsonResponse({'success': False, 'error': str(exc)}, status=400)

