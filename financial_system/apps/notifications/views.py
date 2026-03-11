from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Notification


@login_required
def notification_list_view(request):
    return render(request, "notifications/list.html", {"notifications": Notification.objects.filter(user=request.user)})
