# ============================================================
#  apps/progress/views.py  — Full Phase 6
# ============================================================
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Progress
from apps.courses.models import Enrollment, Course


@login_required
def progress_overview(request):
    if request.user.role != 'student':
        return redirect('accounts:dashboard')

    enrollments = Enrollment.objects.filter(
        student=request.user, is_active=True
    ).select_related('course', 'course__instructor', 'course__category')

    enrolled_data = []
    for enr in enrollments:
        course = enr.course
        total  = course.get_total_lessons()
        done   = Progress.objects.filter(
            student=request.user,
            lesson__module__course=course,
            completed=True
        ).count()
        pct = round((done / total * 100)) if total else 0

        # Quiz performance
        from apps.quizzes.models import QuizAttempt
        quiz_attempts = QuizAttempt.objects.filter(
            student=request.user, quiz__course=course
        )
        best_quiz = quiz_attempts.order_by('-score').first()

        # Assignment status
        from apps.assignments.models import Submission
        submissions = Submission.objects.filter(
            student=request.user,
            assignment__course=course
        )

        enrolled_data.append({
            'enrollment':   enr,
            'course':       course,
            'total':        total,
            'done':         done,
            'pct':          pct,
            'is_complete':  pct == 100,
            'best_quiz':    best_quiz,
            'submissions':  submissions,
        })

    context = {
        'enrolled_data': enrolled_data,
        'total_enrolled':   len(enrolled_data),
        'total_completed':  sum(1 for d in enrolled_data if d['is_complete']),
        'total_in_progress': sum(1 for d in enrolled_data if 0 < d['pct'] < 100),
    }
    return render(request, 'progress/overview.html', context)
