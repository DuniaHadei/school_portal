from django.contrib import admin
from .models import Parent

@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = ('user', 'occupation', 'relation_to_student')
    filter_horizontal = ('students',)
    search_fields = ('user__first_name', 'user__last_name', 'user__username')
