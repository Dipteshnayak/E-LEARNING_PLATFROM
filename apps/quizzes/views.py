# ============================================================
#  apps/quizzes/views.py  — Phase 5
# ============================================================
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db import transaction

from .models import Quiz, Question, Option, QuizAttempt, QuizAttemptAnswer
from .forms import QuizForm, QuestionFormSet, AttemptForm


@login_required
def quiz_detail(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id, is_active=True)
    course = quiz.course

    # Verify enrollment
    from apps.courses.models import Enrollment
    if request.user.role == 'student':
        if not Enrollment.objects.filter(student=request.user, course=course, is_active=True).exists():
            messages.warning(request, 'Enroll in the course to attempt the quiz.')
            return redirect('courses:detail', slug=course.slug)

    attempts = QuizAttempt.objects.filter(student=request.user, quiz=quiz).order_by('-started_at')
    can_attempt = True

    if quiz.max_attempts > 0 and attempts.count() >= quiz.max_attempts:
        can_attempt = False

    best = attempts.order_by('-score').first()
    context = {
        'quiz': quiz,
        'attempts': attempts,
        'can_attempt': can_attempt,
        'best_attempt': best,
    }
    return render(request, 'quizzes/quiz_detail.html', context)


@login_required
def quiz_attempt(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id, is_active=True)
    course = quiz.course

    from apps.courses.models import Enrollment
    if request.user.role == 'student':
        if not Enrollment.objects.filter(student=request.user, course=course, is_active=True).exists():
            messages.error(request, 'You must be enrolled to attempt this quiz.')
            return redirect('courses:detail', slug=course.slug)

    # Check attempt limits
    if quiz.max_attempts > 0:
        count = QuizAttempt.objects.filter(student=request.user, quiz=quiz).count()
        if count >= quiz.max_attempts:
            messages.error(request, f'You have used all {quiz.max_attempts} attempt(s).')
            return redirect('quizzes:detail', quiz_id=quiz_id)

    questions = quiz.questions.prefetch_related('options').order_by('order')

    if request.method == 'POST':
        with transaction.atomic():
            attempt_number = QuizAttempt.objects.filter(
                student=request.user, quiz=quiz
            ).count() + 1

            attempt = QuizAttempt.objects.create(
                student=request.user,
                quiz=quiz,
                total_marks=quiz.get_total_marks(),
                attempt_number=attempt_number,
                submitted_at=timezone.now(),
            )

            total_score = 0
            for question in questions:
                selected_ids = request.POST.getlist(f'question_{question.id}')
                selected_options = Option.objects.filter(
                    pk__in=selected_ids, question=question
                )
                answer = QuizAttemptAnswer.objects.create(
                    attempt=attempt,
                    question=question,
                )
                answer.selected_options.set(selected_options)

                correct_ids = set(
                    question.options.filter(is_correct=True).values_list('id', flat=True)
                )
                selected_set = set(int(i) for i in selected_ids)

                if selected_set == correct_ids:
                    answer.is_correct = True
                    answer.marks_awarded = question.marks
                    total_score += question.marks

                answer.save()

            attempt.score = total_score
            pct = (total_score / attempt.total_marks * 100) if attempt.total_marks else 0
            attempt.passed = pct >= quiz.pass_percentage
            attempt.save()

            # Auto-issue certificate if passed
            if attempt.passed:
                from apps.courses.models import Certificate
                cert, created = Certificate.objects.get_or_create(
                    student=request.user,
                    course=course,
                    defaults={
                        'quiz_attempt': attempt,
                        'score_percentage': round(pct, 1),
                    }
                )
                if created:
                    messages.success(
                        request,
                        f'🎓 Congratulations! You earned an EduLearn Certificate for "{course.title}"!'
                    )

        messages.success(request, f'Quiz submitted! You scored {total_score}/{attempt.total_marks}.')
        return redirect('quizzes:result', attempt_id=attempt.id)

    context = {
        'quiz': quiz,
        'questions': questions,
    }
    return render(request, 'quizzes/quiz_attempt.html', context)


@login_required
def quiz_result(request, attempt_id):
    attempt = get_object_or_404(
        QuizAttempt, pk=attempt_id, student=request.user
    )
    answers = attempt.answers.prefetch_related(
        'question', 'question__options', 'selected_options'
    ).order_by('question__order')

    # Check if a certificate exists for this course
    certificate = None
    if attempt.passed:
        from apps.courses.models import Certificate
        certificate = Certificate.objects.filter(
            student=request.user, course=attempt.quiz.course
        ).first()

    context = {
        'attempt': attempt,
        'answers': answers,
        'certificate': certificate,
    }
    return render(request, 'quizzes/quiz_result.html', context)


# ── Instructor: Create Quiz ──────────────────────────────────
@login_required
def quiz_create(request, slug):
    from apps.courses.models import Course
    course = get_object_or_404(Course, slug=slug, instructor=request.user)

    if request.method == 'POST':
        form = QuizForm(request.POST)
        if form.is_valid():
            quiz = form.save(commit=False)
            quiz.course = course
            quiz.save()
            messages.success(request, f'Quiz "{quiz.title}" created! Now add questions.')
            return redirect('quizzes:question_add', quiz_id=quiz.id)
    else:
        form = QuizForm()

    return render(request, 'quizzes/quiz_form.html', {
        'form': form, 'course': course, 'title': 'Create Quiz'
    })


@login_required
def question_add(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id, course__instructor=request.user)

    if request.method == 'POST':
        q_text   = request.POST.get('question_text', '').strip()
        q_type   = request.POST.get('question_type', 'mcq')
        q_marks  = int(request.POST.get('marks', 1))
        q_expl   = request.POST.get('explanation', '')

        if not q_text:
            messages.error(request, 'Question text is required.')
        else:
            last = quiz.questions.order_by('-order').first()
            order = (last.order + 1) if last else 1
            question = Question.objects.create(
                quiz=quiz, text=q_text, question_type=q_type,
                marks=q_marks, explanation=q_expl, order=order,
            )
            # Save options
            for i in range(1, 7):
                opt_text = request.POST.get(f'option_{i}', '').strip()
                is_correct = request.POST.get(f'correct_{i}') == 'on'
                if opt_text:
                    Option.objects.create(
                        question=question, text=opt_text, is_correct=is_correct
                    )
            messages.success(request, 'Question added!')
            if request.POST.get('add_another'):
                return redirect('quizzes:question_add', quiz_id=quiz.id)
            return redirect('courses:manage', slug=quiz.course.slug)

    context = {'quiz': quiz, 'option_range': range(1, 7)}
    return render(request, 'quizzes/question_add.html', context)

