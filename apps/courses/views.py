# ============================================================
#  apps/courses/views.py  — Full Phase 3 implementation
# ============================================================
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.http import JsonResponse, Http404
from django.views.decorators.http import require_POST
from django.utils import timezone

from .models import Category, Course, Module, Lesson, Enrollment, Certificate
from .forms import CourseForm, ModuleForm, LessonForm


# ── Public: Course list ──────────────────────────────────────
def course_list(request):
    courses = Course.objects.filter(
        status=Course.STATUS_PUBLISHED
    ).select_related('instructor', 'category')

    q = request.GET.get('q', '').strip()
    if q:
        courses = courses.filter(
            Q(title__icontains=q) | Q(description__icontains=q) |
            Q(instructor__first_name__icontains=q) | Q(instructor__last_name__icontains=q)
        )

    cat_slug = request.GET.get('category', '')
    if cat_slug:
        courses = courses.filter(category__slug=cat_slug)

    level = request.GET.get('level', '')
    if level:
        courses = courses.filter(level=level)

    categories = Category.objects.annotate(n=Count('courses')).filter(n__gt=0)
    context = {
        'courses': courses,
        'categories': categories,
        'q': q,
        'cat_slug': cat_slug,
        'level': level,
        'level_choices': Course.LEVEL_CHOICES,
        'total': courses.count(),
    }
    return render(request, 'courses/course_list.html', context)


# ── Public: Course detail ────────────────────────────────────
def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug, status=Course.STATUS_PUBLISHED)
    modules = course.modules.prefetch_related('lessons').order_by('order')

    is_enrolled = False
    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(
            student=request.user, course=course, is_active=True
        ).exists()

    # Find the preview lesson (prefer is_free_preview with video)
    preview_lesson = Lesson.objects.filter(
        module__course=course,
        is_free_preview=True
    ).exclude(video_file='').first()
    if not preview_lesson:
        preview_lesson = Lesson.objects.filter(
            module__course=course
        ).exclude(video_file='').first()

    context = {
        'course': course,
        'modules': modules,
        'is_enrolled': is_enrolled,
        'preview_lesson': preview_lesson,
        'total_lessons': course.get_total_lessons(),
        'enrolled_count': course.get_enrolled_count(),
    }
    return render(request, 'courses/course_detail.html', context)


# ── Enrollment ───────────────────────────────────────────────
@login_required
@require_POST
def enroll(request, slug):
    course = get_object_or_404(Course, slug=slug, status=Course.STATUS_PUBLISHED)

    # If the user is the instructor of this course, allow them straight to learning
    if request.user == course.instructor:
        messages.info(request, f'You are the instructor of "{course.title}". Welcome to your course!')
        return redirect('courses:learn', slug=slug)

    enrollment, created = Enrollment.objects.get_or_create(
        student=request.user, course=course,
        defaults={'is_active': True}
    )
    if not created and not enrollment.is_active:
        enrollment.is_active = True
        enrollment.save()
        messages.success(request, f'Welcome back! You have re-enrolled in "{course.title}".')
    elif created:
        messages.success(request, f'You are now enrolled in "{course.title}". Start learning!')
    else:
        messages.info(request, 'You are already enrolled in this course.')
    return redirect('courses:learn', slug=slug)


# ── Student: Learning interface ──────────────────────────────
def learn(request, slug):
    course = get_object_or_404(Course, slug=slug, status=Course.STATUS_PUBLISHED)
    modules = course.modules.prefetch_related('lessons__resources').order_by('order')

    # Which lesson to show?
    lesson_id = request.GET.get('lesson')
    current_lesson = None
    if lesson_id:
        try:
            current_lesson = Lesson.objects.get(pk=lesson_id, module__course=course)
        except Lesson.DoesNotExist:
            pass

    # Default to first lesson
    if not current_lesson:
        first_module = modules.first()
        if first_module:
            current_lesson = first_module.lessons.order_by('order').first()

    # Access check: enrolled student, course instructor, or admin
    is_enrolled = False
    if request.user.is_authenticated:
        if request.user == course.instructor or request.user.is_superuser or request.user.role == 'admin':
            is_enrolled = True
        else:
            is_enrolled = Enrollment.objects.filter(
                student=request.user, course=course, is_active=True
            ).exists()

    # Free preview check: allow viewing if lesson is free preview
    if not is_enrolled and not (current_lesson and current_lesson.is_free_preview):
        if not request.user.is_authenticated:
            messages.info(request, 'Please sign in to access full course lessons.')
            return redirect(f"/accounts/login/?next={request.path}?lesson={lesson_id or ''}")
        else:
            messages.warning(request, 'Please enroll in this course to access this lesson.')
            return redirect('courses:detail', slug=slug)

    # Progress records (for authenticated enrolled students)
    completed_ids = set()
    completion_pct = 0
    if request.user.is_authenticated and is_enrolled:
        from apps.progress.models import Progress
        completed_ids = set(
            Progress.objects.filter(
                student=request.user,
                lesson__module__course=course,
                completed=True
            ).values_list('lesson_id', flat=True)
        )
        completion_pct = Progress.get_course_completion(request.user, course)

        # Mark current lesson complete (auto-mark on visit)
        if current_lesson:
            Progress.objects.update_or_create(
                student=request.user, lesson=current_lesson,
                defaults={'completed': True, 'completed_at': timezone.now()}
            )
            completed_ids.add(current_lesson.id)

    context = {
        'course': course,
        'modules': modules,
        'current_lesson': current_lesson,
        'completed_ids': completed_ids,
        'completion_pct': completion_pct,
        'is_enrolled': is_enrolled,
    }
    return render(request, 'courses/learn.html', context)


# ── Instructor: Create Course ────────────────────────────────
@login_required
def course_create(request):
    if request.user.role != 'instructor':
        messages.error(request, 'Only instructors can create courses.')
        return redirect('accounts:dashboard')

    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save(commit=False)
            course.instructor = request.user
            course.save()
            messages.success(request, f'Course "{course.title}" created! Now add modules and lessons.')
            return redirect('courses:manage', slug=course.slug)
    else:
        form = CourseForm()

    return render(request, 'courses/course_form.html', {
        'form': form, 'action': 'Create', 'title': 'Create New Course'
    })


# ── Instructor: Edit Course ──────────────────────────────────
@login_required
def course_edit(request, slug):
    course = get_object_or_404(Course, slug=slug, instructor=request.user)

    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course updated successfully!')
            return redirect('courses:manage', slug=course.slug)
    else:
        form = CourseForm(instance=course)

    return render(request, 'courses/course_form.html', {
        'form': form, 'course': course, 'action': 'Edit', 'title': f'Edit: {course.title}'
    })


# ── Instructor: Manage Course ────────────────────────────────
@login_required
def course_manage(request, slug):
    course = get_object_or_404(Course, slug=slug, instructor=request.user)
    modules = course.modules.prefetch_related('lessons').order_by('order')

    if request.method == 'POST':
        # Quick publish/unpublish toggle
        action = request.POST.get('action')
        if action == 'publish':
            course.status = Course.STATUS_PUBLISHED
            course.save()
            messages.success(request, 'Course published successfully!')
        elif action == 'unpublish':
            course.status = Course.STATUS_DRAFT
            course.save()
            messages.info(request, 'Course moved back to draft.')
        return redirect('courses:manage', slug=slug)

    enrollments = Enrollment.objects.filter(course=course, is_active=True).select_related('student')

    context = {
        'course': course,
        'modules': modules,
        'enrollments': enrollments,
        'enrolled_count': enrollments.count(),
    }
    return render(request, 'courses/course_manage.html', context)


# ── Instructor: Add Module ───────────────────────────────────
@login_required
def module_add(request, slug):
    course = get_object_or_404(Course, slug=slug, instructor=request.user)

    if request.method == 'POST':
        form = ModuleForm(request.POST)
        if form.is_valid():
            module = form.save(commit=False)
            module.course = course
            # Auto-assign next order
            last = course.modules.order_by('-order').first()
            module.order = (last.order + 1) if last else 1
            module.save()
            messages.success(request, f'Module "{module.title}" added!')
            return redirect('courses:manage', slug=slug)
    else:
        form = ModuleForm()

    return render(request, 'courses/module_form.html', {
        'form': form, 'course': course, 'title': 'Add Module'
    })


# ── Instructor: Add Lesson ───────────────────────────────────
@login_required
def lesson_add(request, slug, module_id):
    course = get_object_or_404(Course, slug=slug, instructor=request.user)
    module = get_object_or_404(Module, pk=module_id, course=course)

    if request.method == 'POST':
        form = LessonForm(request.POST, request.FILES)
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.module = module
            last = module.lessons.order_by('-order').first()
            lesson.order = (last.order + 1) if last else 1
            lesson.save()
            messages.success(request, f'Lesson "{lesson.title}" added!')
            return redirect('courses:manage', slug=slug)
    else:
        form = LessonForm()

    return render(request, 'courses/lesson_form.html', {
        'form': form, 'course': course, 'module': module, 'title': 'Add Lesson'
    })


# ── Instructor: Edit Lesson ──────────────────────────────────
@login_required
def lesson_edit(request, slug, lesson_id):
    course = get_object_or_404(Course, slug=slug, instructor=request.user)
    lesson = get_object_or_404(Lesson, pk=lesson_id, module__course=course)

    if request.method == 'POST':
        form = LessonForm(request.POST, request.FILES, instance=lesson)
        if form.is_valid():
            form.save()
            messages.success(request, 'Lesson updated!')
            return redirect('courses:manage', slug=slug)
    else:
        form = LessonForm(instance=lesson)

    return render(request, 'courses/lesson_form.html', {
        'form': form, 'course': course, 'module': lesson.module,
        'lesson': lesson, 'title': f'Edit: {lesson.title}'
    })


# ── AJAX: Mark lesson complete ───────────────────────────────
@login_required
@require_POST
def mark_lesson_complete(request, lesson_id):
    from apps.progress.models import Progress
    lesson = get_object_or_404(Lesson, pk=lesson_id)

    # Verify enrollment
    if not Enrollment.objects.filter(
        student=request.user, course=lesson.module.course, is_active=True
    ).exists():
        return JsonResponse({'error': 'Not enrolled'}, status=403)

    progress, _ = Progress.objects.update_or_create(
        student=request.user, lesson=lesson,
        defaults={'completed': True, 'completed_at': timezone.now()}
    )
    pct = Progress.get_course_completion(request.user, lesson.module.course)
    return JsonResponse({'completed': True, 'course_progress': pct})


# ── Certificate View ─────────────────────────────────────────
def certificate_view(request, certificate_id):
    """Public certificate verification page."""
    certificate = get_object_or_404(Certificate, certificate_id=certificate_id)
    context = {
        'certificate': certificate,
    }
    return render(request, 'certificates/certificate.html', context)


@login_required
def my_certificates(request):
    """List all certificates for the current user."""
    certificates = Certificate.objects.filter(
        student=request.user
    ).select_related('course', 'course__instructor')
    context = {
        'certificates': certificates,
    }
    return render(request, 'certificates/my_certificates.html', context)
