from django.contrib import admin
from .models import FeeCategory, FeeStructure, Invoice, Payment

class PaymentInline(admin.TabularInline):
    model = Payment
    extra = 1

@admin.register(FeeCategory)
class FeeCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display = ('category', 'grade_level', 'amount', 'academic_year')
    list_filter = ('grade_level', 'academic_year')

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('student', 'title', 'total_amount', 'status', 'due_date')
    list_filter = ('status', 'due_date')
    search_fields = ('student__user__first_name', 'student__user__last_name', 'title')
    inlines = [PaymentInline]

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('invoice', 'amount', 'payment_date', 'payment_method')
    list_filter = ('payment_date', 'payment_method')
