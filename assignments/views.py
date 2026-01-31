from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Assignment, Submission
from teachers.models import Teacher
from students.models import Student
from academics.models import Division, Subject
from notifications.models import create_notification

@login_required
def create_assignment(request):
    if request.user.role != 'teacher' and not request.user.is_superuser:
        return redirect('dashboard')
    
    teacher_profile = Teacher.objects.filter(user=request.user).first()
    divisions = teacher_profile.divisions.all()
    subjects = teacher_profile.subjects.all()

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        division_id = request.POST.get('division')
        subject_id = request.POST.get('subject')
        due_date = request.POST.get('due_date')
        attachment = request.FILES.get('attachment')

        assignment = Assignment.objects.create(
            teacher=teacher_profile,
            subject_id=subject_id,
            division_id=division_id,
            title=title,
            description=description,
            due_date=due_date,
            attachment=attachment
        )
        
        # تنبيه الطلاب في الفصل الدراسي
        students_to_notify = Student.objects.filter(division_id=division_id)
        for student in students_to_notify:
            create_notification(
                student.user,
                title=f"واجب جديد: {title}",
                message=f"قام المعلم {teacher_profile.user.get_full_name()} بإضافة واجب جديد لمادة {assignment.subject.name}.",
                link=f"/assignments/list/"
            )

        messages.success(request, "تم إضافة الواجب بنجاح!")
        return redirect('dashboard')

    return render(request, 'assignments/create_assignment.html', {
        'divisions': divisions,
        'subjects': subjects
    })

@login_required
def student_assignments(request):
    if request.user.role != 'student':
        return redirect('dashboard')
    
    student_profile = Student.objects.filter(user=request.user).first()
    assignments = Assignment.objects.filter(division=student_profile.division).order_by('-created_at')
    
    # جلب التسليمات السابقة للطالب
    submissions = Submission.objects.filter(student=student_profile)
    submission_ids = submissions.values_list('assignment_id', flat=True)

    return render(request, 'assignments/student_list.html', {
        'assignments': assignments,
        'submission_ids': submission_ids
    })

@login_required
def submit_assignment(request, assignment_id):
    if request.user.role != 'student':
        return redirect('dashboard')
    
    assignment = get_object_or_404(Assignment, id=assignment_id)
    student_profile = Student.objects.filter(user=request.user).first()

    if request.method == 'POST':
        content = request.POST.get('content')
        file_submission = request.FILES.get('file_submission')

        Submission.objects.update_or_create(
            assignment=assignment,
            student=student_profile,
            defaults={
                'content': content,
                'file_submission': file_submission,
                'status': 'pending'
            }
        )
        
        # تنبيه المعلم بتسليم الطالب
        create_notification(
            assignment.teacher.user,
            title=f"تسليم جديد: {assignment.title}",
            message=f"قام الطالب {student_profile.user.get_full_name()} بتسليم حله للواجب.",
            link=f"/assignments/view/{assignment.id}/"
        )

        messages.success(request, "تم تسليم الواجب بنجاح!")
        return redirect('student-assignments')

    return render(request, 'assignments/submit_form.html', {'assignment': assignment})

@login_required
def view_submissions(request, assignment_id):
    if request.user.role != 'teacher' and not request.user.is_superuser:
        return redirect('dashboard')
    
    assignment = get_object_or_404(Assignment, id=assignment_id)
    submissions = assignment.submissions.all().order_by('-submitted_at')
    
    return render(request, 'assignments/teacher_submissions_list.html', {
        'assignment': assignment,
        'submissions': submissions
    })

@login_required
def grade_submission(request, submission_id):
    if request.user.role != 'teacher' and not request.user.is_superuser:
        return redirect('dashboard')
    
    submission = get_object_or_404(Submission, id=submission_id)
    
    if request.method == 'POST':
        grade = request.POST.get('grade')
        feedback = request.POST.get('feedback')
        
        submission.grade = grade
        submission.teacher_feedback = feedback
        submission.status = 'graded'
        submission.save()
        
        # تنبيه الطالب بالنتيجة
        create_notification(
            submission.student.user,
            title=f"تم تصحيح واجبك: {submission.assignment.title}",
            message=f"قام المعلم {request.user.get_full_name()} برصد درجتك في الواجب المنزلي.",
            link=f"/assignments/list/"
        )

        messages.success(request, f"تم رصد درجة الطالب {submission.student.user.get_full_name()} بنجاح!")
        return redirect('view-submissions', assignment_id=submission.assignment.id)
    
    return render(request, 'assignments/grade_form.html', {'submission': submission})
