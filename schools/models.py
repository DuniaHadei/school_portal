from django.db import models

class School(models.Model):
    name = models.CharField(max_length=255, verbose_name="اسم المدرسة")
    address = models.TextField(blank=True, null=True, verbose_name="العنوان")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="رقم الهاتف")
    email = models.EmailField(blank=True, null=True, verbose_name="البريد الإلكتروني")
    logo = models.ImageField(upload_to='school_logos/', blank=True, null=True, verbose_name="شعار المدرسة")
    website = models.URLField(blank=True, null=True, verbose_name="الموقع الإلكتروني")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإضافة")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="تاريخ التحديث")

    class Meta:
        verbose_name = "مدرسة"
        verbose_name_plural = "المدارس"

    def __str__(self):
        return self.name
