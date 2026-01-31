from django.db import models
from django.conf import settings

class Assignment(models.Model):
    teacher = models.ForeignKey('teachers.Teacher', on_delete=models.CASCADE, related_name='assignments', verbose_name="المعلم")
    subject = models.ForeignKey('academics.Subject', on_delete=models.CASCADE, related_name='assignments', verbose_name="المادة")
    division = models.ForeignKey('academics.Division', on_delete=models.CASCADE, related_name='assignments', verbose_name="الفصل/الشعبة")
    title = models.CharField(max_length=255, verbose_name="عنوان الواجب")
    description = models.TextField(verbose_name="وصف الواجب")
    attachment = models.FileField(upload_to='assignments/tasks/', blank=True, null=True, verbose_name="ملف مرفق")
    due_date = models.DateTimeField(verbose_name="تاريخ التسليم النهائي")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "واجب منزلي"
        verbose_name_plural = "الواجبات المنزلية"

    def __str__(self):
        return f"{self.title} - {self.subject.name}"

class Submission(models.Model):
    STATUS_CHOICES = (
        ('pending', 'قيد الانتظار'),
        ('graded', 'تم التصحيح'),
        ('late', 'تسليم متأخر'),
    )

    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions', verbose_name="الواجب")
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE, related_name='submissions', verbose_name="الطالب")
    content = models.TextField(blank=True, null=True, verbose_name="نص الحل")
    file_submission = models.FileField(upload_to='assignments/submissions/', blank=True, null=True, verbose_name="ملف الحل")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="الحالة")
    grade = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True, verbose_name="الدرجة")
    teacher_feedback = models.TextField(blank=True, null=True, verbose_name="ملاحظات المعلم")
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "تسليم واجب"
        verbose_name_plural = "تسليمات الطلاب"
        unique_together = ('assignment', 'student')

    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.assignment.title}"
