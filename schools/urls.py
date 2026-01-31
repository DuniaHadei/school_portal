from django.urls import path
from .views import school_reports

urlpatterns = [
    path('reports/', school_reports, name='school-reports'),
]
