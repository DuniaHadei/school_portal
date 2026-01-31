from django.db import models
from django.conf import settings

class Teacher(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='teacher_profile', verbose_name="المستخدم")
    employee_number = models.CharField(max_length=20, unique=True, verbose_name="الرقم الوظيفي")
    specialization = models.CharField(max_length=100, verbose_name="التخصص")
    qualification = models.CharField(max_length=100, verbose_name="المؤهل العلمي")
    hire_date = models.DateField(verbose_name="تاريخ التعيين")
    
    subjects = models.ManyToManyField('academics.Subject', related_name='teachers', verbose_name="المواد الدراسية")
    divisions = models.ManyToManyField('academics.Division', related_name='teachers', verbose_name="الفصول/الشعب")
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "معلم"
        verbose_name_plural = "المعلمون"

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.specialization}"
