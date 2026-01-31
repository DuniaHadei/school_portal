from django.db import models
from academics.models import Subject
from notifications.models import create_notification

class Exam(models.Model):
    EXAM_TYPES = (
        ('midterm', 'نصف ترم'),
        ('final', 'نهائي'),
        ('quiz', 'اختبار قصير'),
    )

    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='exams', verbose_name="المادة")
    name = models.CharField(max_length=100, verbose_name="اسم الاختبار")
    exam_type = models.CharField(max_length=20, choices=EXAM_TYPES, verbose_name="نوع الاختبار")
    date = models.DateField(verbose_name="التاريخ")
    start_time = models.TimeField(verbose_name="وقت البدء")
    max_score = models.IntegerField(default=100, verbose_name="الدرجة القصوى")
    room = models.CharField(max_length=50, blank=True, null=True, verbose_name="القاعة")

    class Meta:
        verbose_name = "اختبار"
        verbose_name_plural = "الاختبارات"

    def __str__(self):
        return f"{self.subject.name} - {self.name}"

class Mark(models.Model):
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE, related_name='marks', verbose_name="الطالب")
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='marks', verbose_name="الاختبار")
    score = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="الدرجة الحاصل عليها")
    teacher_notes = models.TextField(blank=True, null=True, verbose_name="ملاحظات المعلم")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "درجة طالب"
        verbose_name_plural = "درجات الطلاب"
        unique_together = ('student', 'exam')

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new:
            # تنبيه الطالب
            create_notification(
                self.student.user,
                title="تم رصد درجة جديدة",
                message=f"تم رصد درجتك في اختبار {self.exam.name} لمادة {self.exam.subject.name}.",
                link="/student/report-card/"
            )
            # تنبيه ولي الأمر
            for parent in self.student.parents.all():
                create_notification(
                    parent.user,
                    title="درجة جديدة لأحد الأبناء",
                    message=f"تم رصد درجة لـ {self.student.user.get_full_name()} في {self.exam.name} ({self.exam.subject.name}).",
                    link=f"/student/report-card/{self.student.id}/"
                )

    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.exam.name}: {self.score}"
