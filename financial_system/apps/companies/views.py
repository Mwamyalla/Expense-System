from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def company_list_view(request):
    return render(request, "companies/company_list.html")


@login_required
def branch_list_view(request):
    return render(request, "companies/branch_list.html")
