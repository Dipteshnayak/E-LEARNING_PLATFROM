# ============================================================
#  apps/courses/urls.py  — Full Phase 3 URLs
# ============================================================
from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    # Public (non-slug routes FIRST)
    path('',                               views.course_list,          name='list'),

    # Instructor management (fixed strings before slug patterns)
    path('create/',                        views.course_create,        name='create'),
    path('lesson/<int:lesson_id>/complete/', views.mark_lesson_complete, name='lesson_complete'),

    # Slug-based routes
    path('<slug:slug>/',                   views.course_detail,        name='detail'),
    path('<slug:slug>/enroll/',            views.enroll,               name='enroll'),
    path('<slug:slug>/learn/',             views.learn,                name='learn'),
    path('<slug:slug>/edit/',              views.course_edit,          name='edit'),
    path('<slug:slug>/manage/',            views.course_manage,        name='manage'),
    path('<slug:slug>/modules/add/',       views.module_add,           name='module_add'),
    path('<slug:slug>/modules/<int:module_id>/lessons/add/',
                                           views.lesson_add,           name='lesson_add'),
    path('<slug:slug>/lessons/<int:lesson_id>/edit/',
                                           views.lesson_edit,          name='lesson_edit'),
]
