from django.contrib import admin
from .models import Teacher

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('employee_number', 'get_name', 'specialization', 'hire_date')
    search_fields = ('employee_number', 'user__first_name', 'user__last_name', 'specialization')

    def get_name(self, obj):
        return obj.user.get_full_name()
    get_name.short_description = 'اسم المعلم'
