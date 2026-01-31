from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Invoice, Payment
from students.models import Student
from parents.models import Parent

@login_required
def finance_summary(request):
    user = request.user
    invoices = []
    
    if user.role == 'student':
        student = Student.objects.filter(user=user).first()
        if student:
            invoices = Invoice.objects.filter(student=student).order_by('-created_at')
            
    elif user.role == 'guardian':
        parent_profile = getattr(user, 'parent_profile', None)
        if parent_profile:
            # جلب فواتير جميع الأبناء
            invoices = Invoice.objects.filter(student__in=parent_profile.students.all()).order_by('-created_at')
    
    elif user.role == 'admin' or user.is_superuser:
        invoices = Invoice.objects.all().order_by('-created_at')[:20]

    # حساب إجماليات سريعة
    total_due = sum(inv.balance for inv in invoices if inv.status != 'paid')
    
    return render(request, 'finance/summary.html', {
        'invoices': invoices,
        'total_due': total_due
    })

@login_required
def invoice_detail(request, invoice_id):
    invoice = get_object_or_404(Invoice, id=invoice_id)
    
    # التحقق من الصلاحيات
    if request.user.role == 'student' and invoice.student.user != request.user:
        return redirect('dashboard')
    if request.user.role == 'guardian':
        parent_profile = getattr(request.user, 'parent_profile', None)
        if not parent_profile or invoice.student not in parent_profile.students.all():
            return redirect('dashboard')
            
    return render(request, 'finance/invoice_detail.html', {'invoice': invoice})
