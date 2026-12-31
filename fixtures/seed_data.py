"""
fixtures/seed_data.py
Run with: python fixtures/seed_data.py
Populates the database with demo categories, courses, modules,
lessons, quizzes, questions, and assignments for demonstration.
"""
import os, sys, django

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elearning.settings.development')
django.setup()

from apps.accounts.models import User, InstructorProfile
from apps.courses.models import Category, Course, Module, Lesson, Enrollment
from apps.quizzes.models import Quiz, Question, Option
from apps.assignments.models import Assignment
from django.utils import timezone
from datetime import timedelta

print("🌱 Seeding database...")

# ── Categories ────────────────────────────────────────────────
cats_data = [
    ('Programming',       'bi-code-slash',       'Learn programming languages and software development.'),
    ('Web Development',   'bi-globe',            'Frontend, backend, and full-stack web development.'),
    ('Data Science',      'bi-bar-chart-fill',   'Data analysis, machine learning, and AI.'),
    ('Design',            'bi-palette-fill',     'UI/UX, graphic design, and creative skills.'),
    ('Business',          'bi-briefcase-fill',   'Management, marketing, and entrepreneurship.'),
    ('Mathematics',       'bi-calculator-fill',  'Algebra, calculus, statistics, and more.'),
]
categories = {}
for name, icon, desc in cats_data:
    cat, created = Category.objects.get_or_create(
        name=name,
        defaults={'icon': icon, 'description': desc}
    )
    categories[name] = cat
    print(f"  {'Created' if created else 'Exists '} category: {name}")

# ── Instructors ────────────────────────────────────────────────
instructor_shradha, _ = User.objects.get_or_create(
    username='shradha_khapra',
    defaults={
        'email': 'shradha@elearning.local',
        'first_name': 'Shradha',
        'last_name': 'Khapra',
        'role': 'instructor',
        'is_approved': True,
    }
)
if _:
    instructor_shradha.set_password('Instructor@1234')
    instructor_shradha.save()

InstructorProfile.objects.get_or_create(
    user=instructor_shradha,
    defaults={
        'expertise': 'Python, Full-Stack & Software Engineering',
        'bio': 'Ex-Microsoft Software Engineer, educator, and passionate teacher helping students master coding from scratch.',
        'years_of_experience': 6,
    }
)

instructor_vivek, _ = User.objects.get_or_create(
    username='vivek_ansol',
    defaults={
        'email': 'vivek@elearning.local',
        'first_name': 'Vivek',
        'last_name': 'Ansol',
        'role': 'instructor',
        'is_approved': True,
    }
)
if _:
    instructor_vivek.set_password('Instructor@1234')
    instructor_vivek.save()

InstructorProfile.objects.get_or_create(
    user=instructor_vivek,
    defaults={
        'expertise': 'Data Science, Machine Learning & Analytics',
        'bio': 'Data Scientist and AI Practitioner specializing in Python, NumPy, Pandas, and real-world analytics.',
        'years_of_experience': 5,
    }
)

# Backward compatibility alias
instructor = instructor_shradha

# ── Courses ────────────────────────────────────────────────────
courses_data = [
    {
        'title': 'Complete Python Programming Bootcamp',
        'category': 'Programming',
        'level': 'beginner',
        'short_description': 'Master Python from scratch — variables, loops, OOP, file I/O, and projects.',
        'description': (
            'This comprehensive Python course takes you from absolute beginner to confident programmer. '
            'You will learn core Python concepts through hands-on projects and real-world examples. '
            'By the end, you will be able to write clean, efficient Python programs independently.'
        ),
        'requirements': 'No prior programming experience required\nA computer with Python installed',
        'what_you_learn': (
            'Understand Python syntax and core concepts\n'
            'Work with variables, loops, and functions\n'
            'Apply Object-Oriented Programming\n'
            'Handle files and exceptions\n'
            'Build real-world projects'
        ),
        'modules': [
            {
                'title': 'Getting Started with Python',
                'lessons': [
                    ('Introduction to Python', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 10, True),
                    ('Installing Python & VS Code', 'text', '', 8, True),
                    ('Your First Python Program', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 12, False),
                ]
            },
            {
                'title': 'Python Fundamentals',
                'lessons': [
                    ('Variables and Data Types', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 15, False),
                    ('Control Flow: if / elif / else', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 18, False),
                    ('Loops: for and while', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 20, False),
                    ('Functions and Scope', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 22, False),
                ]
            },
            {
                'title': 'Object-Oriented Programming',
                'lessons': [
                    ('Classes and Objects', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 25, False),
                    ('Inheritance and Polymorphism', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 28, False),
                    ('Exception Handling', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 20, False),
                ]
            },
        ],
        'quiz': {
            'title': 'Python Basics Quiz',
            'pass_percentage': 60,
            'questions': [
                {
                    'text': 'Which keyword is used to define a function in Python?',
                    'type': 'mcq',
                    'marks': 2,
                    'options': [('func', False), ('def', True), ('function', False), ('define', False)],
                    'explanation': 'In Python, the "def" keyword is used to define a function.',
                },
                {
                    'text': 'What is the output of print(2 ** 3)?',
                    'type': 'mcq',
                    'marks': 2,
                    'options': [('6', False), ('8', True), ('5', False), ('9', False)],
                    'explanation': '** is the exponentiation operator. 2**3 = 8.',
                },
                {
                    'text': 'Which of the following are mutable data types in Python?',
                    'type': 'msq',
                    'marks': 3,
                    'options': [('List', True), ('Tuple', False), ('Dictionary', True), ('String', False)],
                    'explanation': 'Lists and Dictionaries are mutable. Tuples and Strings are immutable.',
                },
                {
                    'text': 'Python is a compiled language.',
                    'type': 'tf',
                    'marks': 1,
                    'options': [('True', False), ('False', True)],
                    'explanation': 'Python is an interpreted language, not compiled.',
                },
                {
                    'text': 'What does len("Hello") return?',
                    'type': 'mcq',
                    'marks': 2,
                    'options': [('4', False), ('5', True), ('6', False), ('Error', False)],
                    'explanation': '"Hello" has 5 characters, so len() returns 5.',
                },
            ],
        },
        'assignment': {
            'title': 'Build a Calculator Application',
            'description': (
                'Create a command-line calculator in Python that supports:\n'
                '1. Addition, subtraction, multiplication, division\n'
                '2. Handling division by zero\n'
                '3. A loop that keeps running until the user types "exit"\n\n'
                'Submit your .py file with comments explaining your code.'
            ),
            'max_marks': 50,
            'days_due': 7,
        },
    },
    {
        'title': 'Django Web Development: Build Real Projects',
        'category': 'Web Development',
        'level': 'intermediate',
        'short_description': 'Build professional web apps with Django — views, templates, models, auth & REST APIs.',
        'description': (
            'Take your Python skills to the web with Django. This course covers the full Django stack: '
            'models, views, templates, forms, authentication, REST Framework, and deployment. '
            'You will build multiple real projects including a blog, e-commerce site, and REST API.'
        ),
        'requirements': 'Basic Python knowledge\nFamiliarity with HTML/CSS',
        'what_you_learn': (
            'Set up Django projects and apps\n'
            'Create models, views, and URL patterns\n'
            'Use Django templates and forms\n'
            'Implement user authentication\n'
            'Build REST APIs with Django REST Framework\n'
            'Deploy to production'
        ),
        'modules': [
            {
                'title': 'Django Foundations',
                'lessons': [
                    ('What is Django?', 'text', '', 8, True),
                    ('Project vs App Architecture', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 15, True),
                    ('URL Routing and Views', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 20, False),
                ]
            },
            {
                'title': 'Models and Database',
                'lessons': [
                    ('Creating Django Models', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 22, False),
                    ('Django ORM Queries', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 25, False),
                    ('Migrations Deep Dive', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 18, False),
                ]
            },
        ],
        'quiz': {
            'title': 'Django Fundamentals Quiz',
            'pass_percentage': 70,
            'questions': [
                {
                    'text': 'Which command creates a new Django project?',
                    'type': 'mcq',
                    'marks': 2,
                    'options': [
                        ('django-admin startapp', False),
                        ('django-admin startproject', True),
                        ('python manage.py startproject', False),
                        ('pip install django', False)
                    ],
                    'explanation': 'django-admin startproject <name> creates a new Django project.',
                },
                {
                    'text': 'What does ORM stand for in Django?',
                    'type': 'mcq',
                    'marks': 2,
                    'options': [
                        ('Object Relational Mapping', True),
                        ('Object Resource Manager', False),
                        ('Online Resource Model', False),
                        ('Operational Request Manager', False),
                    ],
                    'explanation': 'ORM stands for Object Relational Mapping.',
                },
            ],
        },
        'assignment': {
            'title': 'Build a Django Blog',
            'description': (
                'Create a simple blog application with Django that includes:\n'
                '1. Post model with title, content, author, and created_at\n'
                '2. List and detail views\n'
                '3. Create/Edit/Delete functionality\n'
                '4. User authentication (login required to create posts)\n\n'
                'Submit a ZIP of your project folder.'
            ),
            'max_marks': 100,
            'days_due': 14,
        },
    },
    {
        'title': 'Data Science with Python: From Zero to Hero',
        'category': 'Data Science',
        'level': 'intermediate',
        'short_description': 'Master NumPy, Pandas, Matplotlib, and Machine Learning with scikit-learn.',
        'description': (
            'Dive into the world of data science using Python. This course covers everything '
            'from data manipulation with Pandas to building machine learning models with scikit-learn. '
            'You will work with real datasets and solve real problems.'
        ),
        'requirements': 'Basic Python knowledge\nBasic statistics understanding',
        'what_you_learn': (
            'Work with NumPy arrays and Pandas DataFrames\n'
            'Create visualizations with Matplotlib and Seaborn\n'
            'Clean and preprocess real-world datasets\n'
            'Build and evaluate machine learning models\n'
            'Apply regression, classification, and clustering'
        ),
        'modules': [
            {
                'title': 'NumPy and Pandas Essentials',
                'lessons': [
                    ('Introduction to NumPy', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 20, True),
                    ('Pandas DataFrames', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 25, False),
                    ('Data Cleaning Techniques', 'video', 'https://www.youtube.com/embed/kqtD5dpn9C8', 30, False),
                ]
            },
        ],
        'quiz': {
            'title': 'Data Science Basics Quiz',
            'pass_percentage': 65,
            'questions': [
                {
                    'text': 'Which library is primarily used for data manipulation in Python?',
                    'type': 'mcq',
                    'marks': 2,
                    'options': [('NumPy', False), ('Pandas', True), ('Matplotlib', False), ('Scikit-learn', False)],
                    'explanation': 'Pandas is the primary library for data manipulation in Python.',
                },
                {
                    'text': 'What does df.head() return by default?',
                    'type': 'mcq',
                    'marks': 2,
                    'options': [('Last 5 rows', False), ('First 5 rows', True), ('All rows', False), ('Column names', False)],
                    'explanation': 'df.head() returns the first 5 rows of a DataFrame by default.',
                },
            ],
        },
        'assignment': {
            'title': 'Exploratory Data Analysis Project',
            'description': (
                'Choose any public dataset (e.g., from Kaggle or UCI) and perform:\n'
                '1. Data loading and initial exploration\n'
                '2. Handling missing values\n'
                '3. At least 5 visualizations with Matplotlib/Seaborn\n'
                '4. Summary of key insights\n\n'
                'Submit a Jupyter Notebook (.ipynb) file.'
            ),
            'max_marks': 75,
            'days_due': 10,
        },
    },
]

# ── Create Courses, Modules, Lessons ─────────────────────────
for cd in courses_data:
    course_instructor = instructor_vivek if 'Django' in cd['title'] else instructor_shradha
    course, created = Course.objects.get_or_create(
        title=cd['title'],
        defaults={
            'instructor': course_instructor,
            'category': categories[cd['category']],
            'level': cd['level'],
            'status': Course.STATUS_PUBLISHED,
            'short_description': cd['short_description'],
            'description': cd['description'],
            'requirements': cd['requirements'],
            'what_you_learn': cd['what_you_learn'],
        }
    )
    print(f"  {'Created' if created else 'Exists '} course: {course.title[:50]}")

    if created:
        # Modules & Lessons
        for m_idx, m_data in enumerate(cd['modules'], 1):
            module = Module.objects.create(
                course=course, title=m_data['title'], order=m_idx
            )
            for l_idx, (title, ltype, url, dur, free) in enumerate(m_data['lessons'], 1):
                content = f"This lesson covers: **{title}**.\n\nPlease watch the video above for detailed explanation." if ltype == 'video' else f"# {title}\n\nThis is a text-based lesson. Content will be added here."
                Lesson.objects.create(
                    module=module, title=title, lesson_type=ltype,
                    video_url=url, content=content,
                    duration_minutes=dur, order=l_idx,
                    is_free_preview=free,
                )

        # Quiz
        qd = cd.get('quiz')
        if qd:
            quiz = Quiz.objects.create(
                course=course,
                title=qd['title'],
                pass_percentage=qd['pass_percentage'],
                time_limit_minutes=30,
                max_attempts=3,
                is_active=True,
            )
            for q_idx, q in enumerate(qd['questions'], 1):
                question = Question.objects.create(
                    quiz=quiz,
                    text=q['text'],
                    question_type=q['type'],
                    marks=q['marks'],
                    explanation=q.get('explanation', ''),
                    order=q_idx,
                )
                for opt_text, is_correct in q['options']:
                    Option.objects.create(
                        question=question, text=opt_text, is_correct=is_correct
                    )

        # Assignment
        ad = cd.get('assignment')
        if ad:
            Assignment.objects.create(
                course=course,
                title=ad['title'],
                description=ad['description'],
                max_marks=ad['max_marks'],
                due_date=timezone.now() + timedelta(days=ad['days_due']),
                allow_late_submission=True,
                is_active=True,
            )

# ── Demo student enrollment ───────────────────────────────────
student, _ = User.objects.get_or_create(
    username='student1',
    defaults={
        'email': 'student@elearning.local',
        'first_name': 'Rahul',
        'last_name': 'Verma',
        'role': 'student',
    }
)
if _:
    student.set_password('Student@1234')
    student.save()

# Enroll demo student in first two courses
for course in Course.objects.filter(status=Course.STATUS_PUBLISHED)[:2]:
    Enrollment.objects.get_or_create(
        student=student, course=course,
        defaults={'is_active': True}
    )
    print(f"  Enrolled student1 in: {course.title[:50]}")

print()
print("✅ Seed data complete!")
print(f"   Categories : {Category.objects.count()}")
print(f"   Courses    : {Course.objects.count()}")
print(f"   Modules    : {Module.objects.count()}")
print(f"   Lessons    : {Lesson.objects.count()}")
print(f"   Quizzes    : {Quiz.objects.count()}")
print(f"   Questions  : {Question.objects.count()}")
print(f"   Assignments: {Assignment.objects.count()}")
print()
print("Demo credentials:")
print("  🔑 Admin       — admin / Admin@1234          → http://127.0.0.1:8000/admin/")
print("  👨‍🏫 Instructor  — instructor1 / Instructor@1234")
print("  🎓 Student     — student1 / Student@1234")
print()
print("Open: http://127.0.0.1:8000/")

