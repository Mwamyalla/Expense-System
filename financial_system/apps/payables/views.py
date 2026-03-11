from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Payable


@login_required
def payable_list_view(request):
    return render(request, "payables/list.html", {"payables": Payable.objects.all()})
