from django.urls import path
from .views import parent_dashboard

urlpatterns = [
    path('dashboard/', parent_dashboard, name='parent-dashboard'),
]
