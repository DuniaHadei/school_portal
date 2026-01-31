from django.contrib import admin
from .models import Attendance

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'division', 'date', 'status', 'teacher')
    list_filter = ('status', 'date', 'division')
    search_fields = ('student__user__first_name', 'student__user__last_name', 'student__student_number')
