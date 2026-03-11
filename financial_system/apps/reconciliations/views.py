from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Reconciliation


@login_required
def reconciliation_list_view(request):
    sessions = Reconciliation.objects.select_related("account")
    return render(request, "reconciliations/list.html", {"sessions": sessions})
