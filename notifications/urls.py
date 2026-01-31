from django.urls import path
from . import views

urlpatterns = [
    path('all/', views.notification_list, name='notification-list'),
    path('read/<int:notification_id>/', views.mark_as_read, name='mark-notification-read'),
]
