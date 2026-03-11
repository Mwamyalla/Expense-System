from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import PettyCashRequest


@login_required
def pettycash_list_view(request):
    return render(request, "pettycash/list.html", {"requests": PettyCashRequest.objects.select_related("requested_by")})
