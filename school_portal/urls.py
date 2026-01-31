from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Academics URLs (Home, Login, Dashboard)
    path('', include('academics.urls')),

    # Students URLs
    path('student/', include('students.urls')),

    # Parents URLs
    path('parent/', include('parents.urls')),

    # Assignments URLs
    path('assignments/', include('assignments.urls')),

    # Attendance URLs
    path('attendance/', include('attendance.urls')),

    # Schools URLs (Reports)
    path('', include('schools.urls')),  # Mapped to root-relative paths in schools/urls.py

    # Other included apps
    path('finance/', include('finance.urls')),
    path('notifications/', include('notifications.urls')),
    path('api/', include('students.urls_api')),

    # Admin
    path('admin/', admin.site.urls),
    path('i18n/', include('django.conf.urls.i18n')),
]

from django.conf import settings
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) if hasattr(settings, 'MEDIA_URL') else []


