from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Budget


@login_required
def budget_list_view(request):
    return render(request, "budgets/list.html", {"budgets": Budget.objects.all()})
