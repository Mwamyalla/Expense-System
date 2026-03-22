from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.report_dashboard, name='dashboard'),
    path('income-summary/', views.income_summary, name='income_summary'),
    path('expense-summary/', views.expense_summary, name='expense_summary'),
]
