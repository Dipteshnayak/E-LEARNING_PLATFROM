"""
Root URL configuration for the E-Learning Platform.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.courses.views import certificate_view, my_certificates

urlpatterns = [
    # Django admin
    path('admin/', admin.site.urls),

    # Application routes
    path('', include('apps.accounts.urls', namespace='accounts')),
    path('courses/', include('apps.courses.urls', namespace='courses')),
    path('resources/', include('apps.resources.urls', namespace='resources')),
    path('quizzes/', include('apps.quizzes.urls', namespace='quizzes')),
    path('assignments/', include('apps.assignments.urls', namespace='assignments')),
    path('progress/', include('apps.progress.urls', namespace='progress')),

    # Certificates
    path('certificates/<str:certificate_id>/', certificate_view, name='certificate_view'),
    path('my-certificates/', my_certificates, name='my_certificates'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

