from django.urls import path
from .views import create_assignment, student_assignments, submit_assignment, view_submissions, grade_submission

urlpatterns = [
    path('create/', create_assignment, name='create-assignment'),
    path('list/', student_assignments, name='student-assignments'),
    path('submit/<int:assignment_id>/', submit_assignment, name='submit-assignment'),
    path('view/<int:assignment_id>/', view_submissions, name='view-submissions'),
    path('grade/<int:submission_id>/', grade_submission, name='grade-submission'),
]
