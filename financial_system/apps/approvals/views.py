from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import ApprovalRequest


@login_required
def approval_list_view(request):
    return render(request, "approvals/list.html", {"approvals": ApprovalRequest.objects.select_related("transaction", "requested_by")})
