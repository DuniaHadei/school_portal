from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Student
from exams.models import Mark, Exam
from django.db.models import Sum, F

@login_required
def student_report_card(request, student_id=None):
    # إذا لم يتم تمرير ID، نأخذ الطالب الحالي (إذا كان صاحب الطلب طالباً)
    if student_id is None:
        if request.user.role == 'student':
            student = get_object_or_404(Student, user=request.user)
        else:
            return redirect('dashboard')
    else:
        # التحقق من الصلاحيات (مدير، أو ولي أمر لهذا الطالب، أو المعلم)
        student = get_object_or_404(Student, id=student_id)
        if request.user.role == 'guardian':
            if not request.user.parent_profile.students.filter(id=student.id).exists():
                return redirect('dashboard')
        elif request.user.role not in ['admin', 'teacher'] and not request.user.is_superuser:
            return redirect('dashboard')

    # جلب الدرجات مجمعة حسب المادة
    marks = Mark.objects.filter(student=student).select_related('exam', 'exam__subject')
    
    report_data = {}
    total_earned = 0
    total_possible = 0

    for mark in marks:
        subject_name = mark.exam.subject.name
        if subject_name not in report_data:
            report_data[subject_name] = {
                'earned': 0,
                'possible': 0,
                'exams': []
            }
        
        report_data[subject_name]['earned'] += mark.score
        report_data[subject_name]['possible'] += mark.exam.max_score
        report_data[subject_name]['exams'].append(mark)
        
        total_earned += mark.score
        total_possible += mark.exam.max_score

    # حساب النسبة المئوية التقريبية
    percentage = (total_earned / total_possible * 100) if total_possible > 0 else 0
    
    # تحديد التقدير
    if percentage >= 90: rating = "ممتاز"
    elif percentage >= 80: rating = "جيد جداً"
    elif percentage >= 70: rating = "جيد"
    elif percentage >= 60: rating = "مقبول"
    else: rating = "ضعيف"

    context = {
        'student': student,
        'report_data': report_data,
        'total_earned': total_earned,
        'total_possible': total_possible,
        'percentage': round(percentage, 2),
        'rating': rating,
        'school': student.user.school
    }
    
    return render(request, 'students/report_card.html', context)
