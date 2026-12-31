# ============================================================
#  apps/accounts/urls.py
# ============================================================
from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    # Home
    path('',                     views.home,                name='home'),

    # Auth
    path('accounts/register/',             views.register,            name='register'),
    path('accounts/register/student/',     views.register_student,    name='register_student'),
    path('accounts/register/instructor/',  views.register_instructor, name='register_instructor'),
    path('accounts/login/',                views.user_login,          name='login'),
    path('accounts/logout/',               views.user_logout,         name='logout'),

    # Firebase Google Sign-In endpoint
    path('accounts/firebase-auth/',        views.firebase_auth,       name='firebase_auth'),

    # Protected
    path('dashboard/',           views.dashboard,           name='dashboard'),
    path('accounts/profile/',    views.profile,             name='profile'),
    path('accounts/password/',   views.change_password,     name='change_password'),
]

