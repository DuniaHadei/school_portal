from django.contrib import admin
from .models import EducationStage, GradeLevel, Subject, Division, Timetable, TimeSlot

# تغيير ترتيب ظهور الأقسام في القائمة الرئيسية
admin.site.index_title = "مرحباً بك في إدارة المدرسة"
admin.site.site_header = "نظام إدارة المدرسة المتميزة"

class AcademicAdmin(admin.ModelAdmin):
    pass

@admin.register(EducationStage)
class EducationStageAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at')

# سنضيف بادئة خفية للأسماء لترتيبها
EducationStage._meta.verbose_name = "1. المراحل الدراسية"
EducationStage._meta.verbose_name_plural = "1. المراحل الدراسية"

GradeLevel._meta.verbose_name = "2. المستويات الدراسية"
GradeLevel._meta.verbose_name_plural = "2. المستويات الدراسية"

Division._meta.verbose_name = "3. الشعب والأقسام"
Division._meta.verbose_name_plural = "3. الشعب والأقسام"

Subject._meta.verbose_name = "4. المواد الدراسية"
Subject._meta.verbose_name_plural = "4. المواد الدراسية"

TimeSlot._meta.verbose_name = "5. توقيت الحصص"
TimeSlot._meta.verbose_name_plural = "5. توقيت الحصص"

Timetable._meta.verbose_name = "6. جداول الحصص"
Timetable._meta.verbose_name_plural = "6. جداول الحصص"

@admin.register(GradeLevel)
class GradeLevelAdmin(admin.ModelAdmin):
    list_display = ('name', 'stage', 'display_order')
    list_filter = ('stage',)

@admin.register(Division)
class DivisionAdmin(admin.ModelAdmin):
    list_display = ('name', 'grade_level', 'capacity')

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'grade_level', 'code')

@admin.register(TimeSlot)
class TimeSlotAdmin(admin.ModelAdmin):
    list_display = ('name', 'start_time', 'end_time')

@admin.register(Timetable)
class TimetableAdmin(admin.ModelAdmin):
    list_display = ('day', 'time_slot', 'subject', 'division', 'teacher')
    list_filter = ('day', 'division', 'teacher')
