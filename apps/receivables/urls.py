from django.urls import path
from . import views

app_name = 'receivables'

urlpatterns = [
    path('', views.receivable_list, name='receivable_list'),
    path('create/', views.receivable_create, name='receivable_create'),
    path('<int:pk>/', views.receivable_detail, name='receivable_detail'),
    path('<int:pk>/edit/', views.receivable_edit, name='receivable_edit'),
]
