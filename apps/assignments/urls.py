# apps/assignments/urls.py
from django.urls import path
from . import views

app_name = 'assignments'

urlpatterns = [
    path('<int:pk>/',                               views.assignment_detail, name='detail'),
    path('course/<slug:slug>/create/',             views.assignment_create, name='create'),
    path('submission/<int:submission_id>/grade/',  views.grade_submission,  name='grade'),
]
