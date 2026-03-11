from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Liability


@login_required
def liability_list_view(request):
    liabilities = Liability.objects.all()
    return render(request, "liabilities/list.html", {"liabilities": liabilities})
