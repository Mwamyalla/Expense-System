from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import AuditLog


@login_required
def audit_list(request):
    user = request.user
    if user.role not in ['admin', 'manager', 'auditor']:
        messages.error(request, 'Access denied. You do not have permission to view audit logs.')
        return redirect('dashboard:index')
        
    logs = AuditLog.objects.select_related('user').all()[:500]
    return render(request, 'audits/audit_list.html', {'logs': logs})
