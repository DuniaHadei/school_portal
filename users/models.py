from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'مدير نظام'),
        ('teacher', 'معلم'),
        ('student', 'طالب'),
        ('guardian', 'ولي أمر'),
    )
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='admin', verbose_name="الدور/الصلاحية")
    school = models.ForeignKey('schools.School', on_delete=models.SET_NULL, null=True, blank=True, verbose_name="المدرسة")
    phone = models.CharField(max_length=15, blank=True, null=True, verbose_name="رقم الهاتف")
    address = models.TextField(blank=True, null=True, verbose_name="العنوان")
    national_id = models.CharField(max_length=15, blank=True, null=True, verbose_name="الرقم الوطني/الهوية")

    class Meta:
        verbose_name = "مستخدم"
        verbose_name_plural = "المستخدمون"

    def save(self, *args, **kwargs):
        if self.role == 'admin':
            self.is_staff = True
        elif self.role == 'student':
            self.is_staff = False
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"
