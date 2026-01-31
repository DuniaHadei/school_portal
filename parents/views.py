from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Parent
from students.models import Student
from attendance.models import Attendance
from exams.models import Mark
from assignments.models import Submission

@login_required
def parent_dashboard(request):
    if request.user.role != 'guardian' and not request.user.is_superuser:
        return redirect('dashboard')
    
    parent_profile = Parent.objects.filter(user=request.user).first()
    if not parent_profile:
        return render(request, 'dashboards/parent.html', {'error': 'لم يتم العثور على ملف شخصي لولي الأمر'})

    children = parent_profile.students.all()
    
    # تحضير البيانات لكل ابن
    children_data = []
    for child in children:
        recent_marks = Mark.objects.filter(student=child).order_by('-created_at')[:5]
        recent_attendance = Attendance.objects.filter(student=child).order_by('-date')[:5]
        pending_assignments_count = Submission.objects.filter(student=child, status='pending').count()
        
        children_data.append({
            'profile': child,
            'recent_marks': recent_marks,
            'recent_attendance': recent_attendance,
            'pending_assignments': pending_assignments_count
        })

    context = {
        'parent': parent_profile,
        'children_data': children_data
    }
    
    return render(request, 'dashboards/parent.html', context)
