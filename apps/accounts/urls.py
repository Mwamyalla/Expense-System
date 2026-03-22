from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('', views.account_list, name='account_list'),
    path('create/', views.account_create, name='account_create'),
    path('<int:pk>/edit/', views.account_edit, name='account_edit'),
    path('<int:pk>/', views.account_detail, name='account_detail'),
    path('transfer/', views.account_transfer, name='account_transfer'),
]
