from django.urls import path
from . import views

app_name = 'payables'

urlpatterns = [
    path('', views.payable_list, name='payable_list'),
    path('create/', views.payable_create, name='payable_create'),
    path('<int:pk>/', views.payable_detail, name='payable_detail'),
    path('<int:pk>/edit/', views.payable_edit, name='payable_edit'),
]
