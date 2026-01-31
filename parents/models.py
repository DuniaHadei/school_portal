from django.db import models
from django.conf import settings

class Parent(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='parent_profile', verbose_name="المستخدم")
    occupation = models.CharField(max_length=100, blank=True, null=True, verbose_name="المهنة")
    relation_to_student = models.CharField(max_length=50, blank=True, null=True, verbose_name="صلة القرابة")
    
    students = models.ManyToManyField('students.Student', related_name='parents', verbose_name="الأبناء/الطلاب")

    class Meta:
        verbose_name = "ولي أمر"
        verbose_name_plural = "أولياء الأمور"

    def __str__(self):
        return f"{self.user.get_full_name()} (ولي أمر)"
