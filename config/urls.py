"""
Root URL configuration.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.dashboard.urls')),
    path('', include('apps.users.urls')),
    path('companies/', include('apps.companies.urls')),
    path('accounts/', include('apps.accounts.urls')),
    path('categories/', include('apps.categories.urls')),
    path('transactions/', include('apps.transactions.urls')),
    path('income/', include('apps.income.urls')),
    path('expenses/', include('apps.expenses.urls')),
    path('budgets/', include('apps.budgets.urls')),
    path('approvals/', include('apps.approvals.urls')),
    path('receivables/', include('apps.receivables.urls')),
    path('payables/', include('apps.payables.urls')),
    path('petty-cash/', include('apps.pettycash.urls')),
    path('reports/', include('apps.reports.urls')),
    path('notifications/', include('apps.notifications.urls')),
    path('audits/', include('apps.audits.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
