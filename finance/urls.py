from django.urls import path
from . import views

urlpatterns = [
    path('summary/', views.finance_summary, name='finance-summary'),
    path('invoice/<int:invoice_id>/', views.invoice_detail, name='invoice-detail'),
]
