from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Receivable


@login_required
def receivable_list_view(request):
    return render(request, "receivables/list.html", {"receivables": Receivable.objects.all()})
