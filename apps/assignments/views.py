# apps/assignments/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Assignment, Submission
from .forms import AssignmentForm, SubmissionForm


@login_required
def assignment_detail(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk, is_active=True)
    course = assignment.course

    from apps.courses.models import Enrollment
    if request.user.role == 'student':
        if not Enrollment.objects.filter(student=request.user, course=course, is_active=True).exists():
            messages.warning(request, 'Enroll in the course to view this assignment.')
            return redirect('courses:detail', slug=course.slug)

    submission = None
    if request.user.role == 'student':
        submission = Submission.objects.filter(assignment=assignment, student=request.user).first()

    if request.method == 'POST' and request.user.role == 'student' and not submission:
        form = SubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            sub = form.save(commit=False)
            sub.assignment = assignment
            sub.student = request.user
            # Check if late
            if assignment.due_date and timezone.now() > assignment.due_date:
                if not assignment.allow_late_submission:
                    messages.error(request, 'The submission deadline has passed.')
                    return redirect('assignments:detail', pk=pk)
                sub.is_late = True
            sub.save()
            messages.success(request, 'Assignment submitted successfully!')
            return redirect('assignments:detail', pk=pk)
    else:
        form = SubmissionForm()

    # Instructor: list submissions
    submissions = None
    if request.user.role == 'instructor':
        submissions = Submission.objects.filter(assignment=assignment).select_related('student')

    context = {
        'assignment': assignment,
        'submission': submission,
        'form': form,
        'submissions': submissions,
    }
    return render(request, 'assignments/assignment_detail.html', context)


@login_required
def assignment_create(request, slug):
    from apps.courses.models import Course
    course = get_object_or_404(Course, slug=slug, instructor=request.user)
    if request.method == 'POST':
        form = AssignmentForm(request.POST, request.FILES)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.course = course
            assignment.save()
            messages.success(request, f'Assignment "{assignment.title}" created!')
            return redirect('courses:manage', slug=slug)
    else:
        form = AssignmentForm()
    return render(request, 'assignments/assignment_form.html', {
        'form': form, 'course': course, 'title': 'Create Assignment'
    })


@login_required
def grade_submission(request, submission_id):
    submission = get_object_or_404(Submission, pk=submission_id,
                                   assignment__course__instructor=request.user)
    if request.method == 'POST':
        marks = request.POST.get('marks_obtained')
        feedback = request.POST.get('instructor_feedback', '')
        try:
            marks = int(marks)
            if 0 <= marks <= submission.assignment.max_marks:
                submission.marks_obtained = marks
                submission.instructor_feedback = feedback
                submission.status = Submission.STATUS_GRADED
                submission.graded_at = timezone.now()
                submission.save()
                messages.success(request, f'Submission graded: {marks}/{submission.assignment.max_marks}')
            else:
                messages.error(request, f'Marks must be between 0 and {submission.assignment.max_marks}')
        except (ValueError, TypeError):
            messages.error(request, 'Invalid marks value.')
        return redirect('assignments:detail', pk=submission.assignment.id)
    return render(request, 'assignments/grade_submission.html', {'submission': submission})

