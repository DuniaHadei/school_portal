from django.db import models
from django.conf import settings

class Notification(models.Model):
    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications', verbose_name="المستلم")
    title = models.CharField(max_length=200, verbose_name="العنوان")
    message = models.TextField(verbose_name="الرسالة")
    link = models.CharField(max_length=255, blank=True, null=True, verbose_name="رابط الإجراء")
    is_read = models.BooleanField(default=False, verbose_name="مقروء")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ التنبيه")

    class Meta:
        verbose_name = "تنبيه"
        verbose_name_plural = "التنبيهات"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.recipient.username}"

def create_notification(user, title, message, link=None):
    return Notification.objects.create(
        recipient=user,
        title=title,
        message=message,
        link=link
    )
