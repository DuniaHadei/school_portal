from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from academics.models import Division
from students.models import Student
from .models import Attendance
from teachers.models import Teacher
from datetime import date

@login_required
def mark_attendance(request, division_id):
    # التأكد أن المستخدم معلم
    if request.user.role != 'teacher' and not request.user.is_superuser:
        return redirect('dashboard')
    
    division = get_object_or_404(Division, id=division_id)
    students = Student.objects.filter(division=division).order_by('user__first_name')
    today = date.today()
    
    # الحصول على الملف الشخصي للمعلم
    teacher_profile = Teacher.objects.filter(user=request.user).first()

    if request.method == 'POST':
        for student in students:
            status = request.POST.get(f'status_{student.id}')
            remarks = request.POST.get(f'remarks_{student.id}', '')
            
            if status:
                Attendance.objects.update_or_create(
                    student=student,
                    division=division,
                    date=today,
                    defaults={
                        'status': status,
                        'remarks': remarks,
                        'teacher': teacher_profile
                    }
                )
        return redirect('dashboard')

    # جلب الحضور المسجل مسبقاً لهذا اليوم إن وجد لملء الحقول
    existing_attendance = Attendance.objects.filter(division=division, date=today).values('student_id', 'status', 'remarks')
    attendance_dict = {a['student_id']: (a['status'], a['remarks']) for a in existing_attendance}

    context = {
        'division': division,
        'students': students,
        'today': today,
        'attendance_dict': attendance_dict
    }
    return render(request, 'attendance/mark_attendance.html', context)
