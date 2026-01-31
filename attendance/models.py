from django.db import models
from django.conf import settings

class Attendance(models.Model):
    STATUS_CHOICES = (
        ('present', 'حاضر'),
        ('absent', 'غائب'),
        ('late', 'متأخر'),
        ('excused', 'مبعذر'),
    )

    student = models.ForeignKey('students.Student', on_delete=models.CASCADE, related_name='attendances', verbose_name="الطالب")
    division = models.ForeignKey('academics.Division', on_delete=models.CASCADE, related_name='attendances', verbose_name="الشعبة/الفصل")
    teacher = models.ForeignKey('teachers.Teacher', on_delete=models.SET_NULL, null=True, verbose_name="المعلم")
    date = models.DateField(verbose_name="التاريخ")
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='present', verbose_name="الحالة")
    remarks = models.TextField(blank=True, null=True, verbose_name="ملاحظات")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "تحضير الطالب"
        verbose_name_plural = "سجلات الحضور والغياب"
        unique_together = ('student', 'division', 'date')

    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.date} - {self.get_status_display()}"
