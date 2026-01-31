from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Avg
from students.models import Student
from teachers.models import Teacher
from exams.models import Mark, Exam
from academics.models import Subject

@login_required
def school_reports(request):
    school = request.user.school
    
    # إذا لم يكن المستخدم مرتبطاً بمدرسة وليس superuser، فربما لا يرى شيئاً
    if not school and not request.user.is_superuser:
        return render(request, 'schools/reports.html', {'error': 'لم يتم العثور على مدرسة مرتبطة'})

    # 1. توزيع الطلاب حسب المستوى الدراسي
    if school:
        students_by_grade = Student.objects.filter(user__school=school).values('grade_level__name').annotate(count=Count('id'))
        
        # 2. متوسط الدرجات حسب المادة
        subject_performance = Mark.objects.filter(student__user__school=school).values('exam__subject__name').annotate(avg_score=Avg('score'))
        
        # 3. إحصائيات المعلمين حسب التخصص
        teachers_by_specialization = Teacher.objects.filter(user__school=school).values('specialization').annotate(count=Count('id'))
        
        # 4. نسب النجاح (درجة > 50)
        total_marks = Mark.objects.filter(student__user__school=school).count()
        passing_marks = Mark.objects.filter(student__user__school=school, score__gte=50).count()
        pass_rate = (passing_marks / total_marks * 100) if total_marks > 0 else 0
    else:
        # للمدير العام (Superuser) عرض إحصائيات عامة لكل المدارس
        students_by_grade = Student.objects.values('grade_level__name').annotate(count=Count('id'))
        subject_performance = Mark.objects.values('exam__subject__name').annotate(avg_score=Avg('score'))
        teachers_by_specialization = Teacher.objects.values('specialization').annotate(count=Count('id'))
        total_marks = Mark.objects.count()
        passing_marks = Mark.objects.filter(score__gte=50).count()
        pass_rate = (passing_marks / total_marks * 100) if total_marks > 0 else 0

    context = {
        'school': school,
        'students_by_grade': students_by_grade,
        'subject_performance': subject_performance,
        'teachers_by_specialization': teachers_by_specialization,
        'pass_rate': round(pass_rate, 1),
        'total_marks': total_marks
    }
    
    return render(request, 'schools/reports.html', context)
