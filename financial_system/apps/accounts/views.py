from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def account_list_view(request):
    return render(request, "accounts/account_list.html")
