from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def category_list_view(request):
    return render(request, "categories/category_list.html")
