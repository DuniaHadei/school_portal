from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_number', 'get_name', 'grade_level', 'division', 'status')
    list_filter = ('grade_level', 'status', 'gender')
    search_fields = ('student_number', 'user__first_name', 'user__last_name')

    def get_name(self, obj):
        return obj.user.get_full_name()
    get_name.short_description = 'اسم الطالب'
