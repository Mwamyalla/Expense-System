from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import RecurringTransaction


@login_required
def recurring_list_view(request):
    rules = RecurringTransaction.objects.select_related("owner", "account", "category")
    return render(request, "recurring/list.html", {"rules": rules})
