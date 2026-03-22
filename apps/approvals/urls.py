from django.urls import path
from . import views

app_name = 'approvals'

urlpatterns = [
    path('', views.approval_list, name='approval_list'),
    path('<int:pk>/', views.approval_detail, name='approval_detail'),
    path('submit/<int:tx_id>/', views.submit_request, name='submit_request'),
]
