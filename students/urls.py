from django.urls import path
from .views import student_report_card

urlpatterns = [
    path('report-card/', student_report_card, name='student-report-card'),
    path('report-card/<int:student_id>/', student_report_card, name='view-student-report-card'),
]
