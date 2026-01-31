
from django.db import models

class EducationStage(models.Model):
    school = models.ForeignKey('schools.School', on_delete=models.CASCADE, related_name='education_stages', verbose_name="المدرسة", null=True, blank=True)
    name = models.CharField(max_length=100, verbose_name="اسم المرحلة")
    description = models.TextField(blank=True, null=True, verbose_name="الوصف")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإنشاء")

    class Meta:
        verbose_name = "مرحلة دراسية"
        verbose_name_plural = "المراحل الدراسية"

    def __str__(self):
        return self.name

class GradeLevel(models.Model):
    stage = models.ForeignKey(EducationStage, on_delete=models.CASCADE, related_name='grades', verbose_name="المرحلة")
    name = models.CharField(max_length=100, verbose_name="اسم المستوى/الصف")
    display_order = models.IntegerField(default=0, verbose_name="ترتيب العرض")

    class Meta:
        verbose_name = "مستوى دراسي"
        verbose_name_plural = "المستويات الدراسية"
        ordering = ['display_order', 'id']

    def __str__(self):
        return f"{self.stage.name} - {self.name}"

class Subject(models.Model):
    grade_level = models.ForeignKey(GradeLevel, on_delete=models.CASCADE, related_name='subjects', verbose_name="المستوى الدراسي")
    name = models.CharField(max_length=100, verbose_name="اسم المادة")
    code = models.CharField(max_length=20, blank=True, null=True, verbose_name="كود المادة")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "مادة دراسية"
        verbose_name_plural = "المواد الدراسية"

    def __str__(self):
        return self.name

class Division(models.Model):
    grade_level = models.ForeignKey(GradeLevel, on_delete=models.CASCADE, related_name='divisions', verbose_name="المستوى الدراسي")
    name = models.CharField(max_length=50, verbose_name="اسم الشعبة/القسم")
    capacity = models.IntegerField(default=30, verbose_name="السعة الاستيعابية")

    class Meta:
        verbose_name = "شعبة/قسم"
        verbose_name_plural = "الشعب والأقسام"

    def __str__(self):
        return f"{self.grade_level.name} - {self.name}"

class TimeSlot(models.Model):
    name = models.CharField(max_length=50, verbose_name="اسم الحصة/الفترة")
    start_time = models.TimeField(verbose_name="وقت البدء")
    end_time = models.TimeField(verbose_name="وقت الانتهاء")

    class Meta:
        verbose_name = "فترة زمنية/حصة"
        verbose_name_plural = "الفترات الزمنية/الحصص"
        ordering = ['start_time']

    def __str__(self):
        return f"{self.name} ({self.start_time.strftime('%H:%M')} - {self.end_time.strftime('%H:%M')})"

class Timetable(models.Model):
    DAY_CHOICES = (
        ('sunday', 'الأحد'),
        ('monday', 'الأثنين'),
        ('tuesday', 'الثلاثاء'),
        ('wednesday', 'الأربعاء'),
        ('thursday', 'الخميس'),
        ('friday', 'الجمعة'),
        ('saturday', 'السبت'),
    )

    division = models.ForeignKey(Division, on_delete=models.CASCADE, related_name='timetable', verbose_name="الشعبة/الفصل")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, verbose_name="المادة")
    teacher = models.ForeignKey('teachers.Teacher', on_delete=models.CASCADE, verbose_name="المعلم")
    day = models.CharField(max_length=15, choices=DAY_CHOICES, verbose_name="اليوم")
    time_slot = models.ForeignKey(TimeSlot, on_delete=models.CASCADE, verbose_name="الحصة/الفترة")
    room = models.CharField(max_length=50, blank=True, null=True, verbose_name="القاعة/الغرفة")

    class Meta:
        verbose_name = "جدول حصص"
        verbose_name_plural = "جداول الحصص"
        unique_together = ('division', 'day', 'time_slot')

    def __str__(self):
        return f"{self.get_day_display()} - {self.time_slot.name} - {self.subject.name} ({self.division.name})"
