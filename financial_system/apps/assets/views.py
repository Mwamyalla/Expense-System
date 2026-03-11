from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Asset


@login_required
def asset_list_view(request):
    assets = Asset.objects.all()
    return render(request, "assets/list.html", {"assets": assets})
