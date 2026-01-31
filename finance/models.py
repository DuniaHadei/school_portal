from django.db import models
from django.conf import settings
from students.models import Student
from academics.models import GradeLevel
from notifications.models import create_notification

class FeeCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="نوع الرسوم")
    description = models.TextField(blank=True, null=True, verbose_name="الوصف")

    class Meta:
        verbose_name = "فئة رسوم"
        verbose_name_plural = "فئات الرسوم"

    def __str__(self):
        return self.name

class FeeStructure(models.Model):
    category = models.ForeignKey(FeeCategory, on_delete=models.CASCADE, verbose_name="الفئة")
    grade_level = models.ForeignKey(GradeLevel, on_delete=models.CASCADE, verbose_name="المستوى الدراسي")
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="المبلغ")
    academic_year = models.CharField(max_length=20, verbose_name="السنة الدراسية")

    class Meta:
        verbose_name = "هيكل الرسوم"
        verbose_name_plural = "هياكل الرسوم"
        unique_together = ('category', 'grade_level', 'academic_year')

    def __str__(self):
        return f"{self.category.name} - {self.grade_level.name} ({self.academic_year})"

class Invoice(models.Model):
    STATUS_CHOICES = (
        ('unpaid', 'غير مدفوع'),
        ('partial', 'مدفوع جزئياً'),
        ('paid', 'مدفوع بالكامل'),
    )
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='invoices', verbose_name="الطالب")
    fee_structure = models.ForeignKey(FeeStructure, on_delete=models.SET_NULL, null=True, verbose_name="بند الرسوم")
    title = models.CharField(max_length=200, verbose_name="عنوان الفاتورة")
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="المبلغ الإجمالي")
    due_date = models.DateField(verbose_name="تاريخ الاستحقاق")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='unpaid', verbose_name="الحالة")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "فاتورة"
        verbose_name_plural = "الفواتير"

    @property
    def paid_amount(self):
        return self.payments.aggregate(models.Sum('amount'))['amount__sum'] or 0

    @property
    def balance(self):
        return self.total_amount - self.paid_amount

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new:
            # تنبيه ولي أمر الطالب
            for parent in self.student.parents.all():
                create_notification(
                    parent.user,
                    title="فاتورة جديدة مستحقة",
                    message=f"تم إصدار فاتورة جديدة للطلب {self.student.user.get_full_name()} بعنوان: {self.title}.",
                    link="/finance/summary/"
                )

    def __str__(self):
        return f"فاتورة {self.student.user.get_full_name()} - {self.title}"

class Payment(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='payments', verbose_name="الفاتورة")
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="المبلغ المدفوع")
    payment_date = models.DateField(auto_now_add=True, verbose_name="تاريخ الدفع")
    payment_method = models.CharField(max_length=50, choices=(
        ('cash', 'نقدي'),
        ('bank_transfer', 'تحويل بنكي'),
        ('card', 'بطاقة مدى/ائتمان'),
    ), verbose_name="طريقة الدفع")
    reference_number = models.CharField(max_length=100, blank=True, null=True, verbose_name="رقم المرجع/الإيصال")
    remarks = models.TextField(blank=True, null=True, verbose_name="ملاحظات")

    class Meta:
        verbose_name = "عملية دفع"
        verbose_name_plural = "عمليات الدفع"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        # تحديث حالة الفاتورة تلقائياً
        invoice = self.invoice
        if invoice.balance <= 0:
            invoice.status = 'paid'
        elif invoice.paid_amount > 0:
            invoice.status = 'partial'
        else:
            invoice.status = 'unpaid'
        invoice.save()

        if is_new:
            # تنبيه ولي الأمر بتأكيد الدفع
            for parent in invoice.student.parents.all():
                create_notification(
                    parent.user,
                    title="تأكيد استلام دفعة مالية",
                    message=f"تم استلام مبلغ {self.amount} ر.س كدفعة لـ {invoice.title} الخاصة بـ {invoice.student.user.get_full_name()}.",
                    link=f"/finance/invoice/{invoice.id}/"
                )

    def __str__(self):
        return f"دفع {self.amount} لـ {self.invoice.student.user.get_full_name()}"
