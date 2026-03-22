from django.urls import path
from . import views

app_name = 'pettycash'

urlpatterns = [
    path('accounts/', views.account_list, name='account_list'),
    path('accounts/<int:pk>/', views.account_detail, name='account_detail'),
    path('accounts/<int:pk>/replenish/', views.replenish_account, name='replenish_account'),
    path('requests/create/', views.request_create, name='request_create'),
    path('requests/<int:pk>/', views.request_detail, name='request_detail'),
    path('requests/<int:pk>/issue/', views.request_issue, name='request_issue'),
    path('requests/<int:pk>/retire/', views.request_retire, name='request_retire'),
]
