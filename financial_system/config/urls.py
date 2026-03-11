from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.dashboard.urls")),
    path("", include("apps.users.urls")),
    path("", include("apps.companies.urls")),
    path("", include("apps.accounts.urls")),
    path("", include("apps.categories.urls")),
    path("", include("apps.transactions.urls")),
    path("", include("apps.reports.urls")),
    path("", include("apps.budgets.urls")),
    path("", include("apps.approvals.urls")),
    path("", include("apps.notifications.urls")),
    path("", include("apps.pettycash.urls")),
    path("", include("apps.receivables.urls")),
    path("", include("apps.payables.urls")),
    path("", include("apps.audits.urls")),
    path("", include("apps.reconciliations.urls")),
    path("", include("apps.recurring.urls")),
    path("", include("apps.assets.urls")),
    path("", include("apps.liabilities.urls")),
    path("", include("apps.intelligence.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
