from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import AuditLog


@login_required
def audit_log_list_view(request):
    logs = AuditLog.objects.select_related("user")[:100]
    return render(request, "audits/list.html", {"logs": logs})
