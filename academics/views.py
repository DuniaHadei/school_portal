from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from students.models import Student
from teachers.models import Teacher
from academics.models import EducationStage, GradeLevel, Subject, Division, Timetable, TimeSlot
from exams.models import Exam, Mark
from assignments.models import Assignment, Submission
from django.contrib.auth import get_user_model

User = get_user_model()

def home(request):
    context = {
        'student_count': Student.objects.count(),
        'teacher_count': Teacher.objects.count(),
    }
    return render(request, 'index.html', context)

@login_required
def dashboard_view(request):
    # توجيه الطالب
    if request.user.role == 'student':
        student_profile = Student.objects.filter(user=request.user).first()
        subjects = Subject.objects.filter(grade_level=student_profile.grade_level) if student_profile else []
        exams = Exam.objects.filter(subject__grade_level=student_profile.grade_level).order_by('date') if student_profile else []
        context = {'student': student_profile, 'subjects': subjects, 'exams': exams}
        return render(request, 'dashboards/student.html', context)
    
    # توجيه المعلم
    elif request.user.role == 'teacher':
        teacher_profile = Teacher.objects.filter(user=request.user).first()
        if not teacher_profile:
            return render(request, 'dashboards/teacher.html', {'error': 'لم يتم العثور على ملف شخصي للمعلم'})
        
        divisions = teacher_profile.divisions.all()
        subjects = teacher_profile.subjects.all()
        assignments = Assignment.objects.filter(teacher=teacher_profile).order_by('-created_at')
        
        # إحصائيات سريعة للمعلم
        teacher_stats = {
            'total_students': Student.objects.filter(division__in=divisions).count(),
            'total_divisions': divisions.count(),
            'total_subjects': subjects.count(),
        }
        
        context = {
            'teacher': teacher_profile,
            'divisions': divisions,
            'subjects': subjects,
            'assignments': assignments,
            'stats': teacher_stats
        }
        return render(request, 'dashboards/teacher.html', context)

    # توجيه ولي الأمر
    elif request.user.role == 'guardian':
        return redirect('parent-dashboard')

    # توجيه المدير (اللوحة الجديدة الفاخرة)
    elif request.user.is_staff or request.user.role == 'admin':
        school = request.user.school
        
        # تصفية البيانات حسب المدرسة إذا كان المستخدم منتمِيًا لمدرسة معينة
        if school:
            students_qs = Student.objects.filter(user__school=school)
            teachers_qs = Teacher.objects.filter(user__school=school)
            users_qs = User.objects.filter(school=school)
            stages_qs = EducationStage.objects.filter(school=school)
            recent_users_qs = User.objects.filter(school=school)
        else:
            students_qs = Student.objects.all()
            teachers_qs = Teacher.objects.all()
            users_qs = User.objects.all()
            stages_qs = EducationStage.objects.all()
            recent_users_qs = User.objects.all()

        context = {
            'stats': {
                'students': students_qs.count(),
                'teachers': teachers_qs.count(),
                'users': users_qs.count(),
                'stages': stages_qs.count(),
            },
            'recent_users': recent_users_qs.order_by('-date_joined')[:5]
        }
        return render(request, 'dashboards/management.html', context)
    
    return redirect('/admin/')

@login_required
def timetable_view(request):
    user = request.user
    timetable_data = {}
    days = Timetable.DAY_CHOICES
    
    if user.role == 'student':
        student = Student.objects.filter(user=user).first()
        if student and student.division:
            for day_code, day_name in days:
                timetable_data[day_name] = Timetable.objects.filter(division=student.division, day=day_code).order_by('time_slot__start_time')
    
    elif user.role == 'teacher':
        teacher = Teacher.objects.filter(user=user).first()
        if teacher:
            for day_code, day_name in days:
                timetable_data[day_name] = Timetable.objects.filter(teacher=teacher, day=day_code).order_by('time_slot__start_time')
    
    elif user.role == 'guardian':
        child_id = request.GET.get('child_id')
        if child_id:
            student = get_object_or_404(Student, id=child_id)
        else:
            parent_profile = getattr(user, 'parent_profile', None)
            student = parent_profile.students.first() if parent_profile else None
            
        if student and student.division:
            for day_code, day_name in days:
                timetable_data[day_name] = Timetable.objects.filter(division=student.division, day=day_code).order_by('time_slot__start_time')

    context = {
        'timetable_data': timetable_data,
        'days': days,
    }
    return render(request, 'academics/timetable.html', context)

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(username=u, password=p)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "اسم المستخدم أو كلمة المرور غير صحيحة")
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')
