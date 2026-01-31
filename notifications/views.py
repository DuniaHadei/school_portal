from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Notification

@login_required
def notification_list(request):
    notifications = Notification.objects.filter(recipient=request.user)
    # بمجرد الدخول لهذه الصفحة، نعتبر أن المستخدم رأى التنبيهات
    notifications.filter(is_read=False).update(is_read=True)
    return render(request, 'notifications/list.html', {'notifications': notifications})

@login_required
def mark_as_read(request, notification_id):
    notification = Notification.objects.filter(id=notification_id, recipient=request.user).first()
    if notification:
        notification.is_read = True
        notification.save()
    return redirect(request.META.get('HTTP_REFERER', 'dashboard'))
