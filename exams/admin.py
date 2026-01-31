from django.contrib import admin
from .models import Exam, Mark

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ('name', 'subject', 'exam_type', 'date', 'room')
    list_filter = ('exam_type', 'date', 'subject__grade_level')
    search_fields = ('name', 'subject__name')

@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ('student', 'exam', 'score', 'created_at')
    list_filter = ('exam__subject', 'exam__exam_type')
    search_fields = ('student__user__first_name', 'exam__name')
