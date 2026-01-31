from django.db import models
from django.conf import settings
from academics.models import GradeLevel, Division

class Student(models.Model):
    GENDER_CHOICES = (
        ('male', 'ذكر'),
        ('female', 'أنثى'),
    )
    STATUS_CHOICES = (
        ('active', 'نشط'),
        ('suspended', 'موقوف'),
        ('graduated', 'متخرج'),
    )

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile', verbose_name="المستخدم")
    student_number = models.CharField(max_length=20, unique=True, verbose_name="رقم الطالب")
    birth_date = models.DateField(verbose_name="تاريخ الميلاد")
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, verbose_name="الجنس")
    
    grade_level = models.ForeignKey(GradeLevel, on_delete=models.SET_NULL, null=True, verbose_name="المستوى الدراسي")
    division = models.ForeignKey(Division, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="الشعبة/القسم")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name="الحالة")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "طالب"
        verbose_name_plural = "الطلاب"

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.student_number})"
