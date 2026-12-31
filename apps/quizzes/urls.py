# apps/quizzes/urls.py
from django.urls import path
from . import views

app_name = 'quizzes'

urlpatterns = [
    path('<int:quiz_id>/',                views.quiz_detail,   name='detail'),
    path('<int:quiz_id>/attempt/',        views.quiz_attempt,  name='attempt'),
    path('result/<int:attempt_id>/',      views.quiz_result,   name='result'),
    path('course/<slug:slug>/create/',    views.quiz_create,   name='create'),
    path('<int:quiz_id>/questions/add/',  views.question_add,  name='question_add'),
]
