from .models import Notification

def notifications(request):
    if request.user.is_authenticated:
        unread = Notification.objects.filter(user=request.user, is_read=False).order_by('-created_at')[:5]
        count = Notification.objects.filter(user=request.user, is_read=False).count()
        return {'unread_notifications': unread, 'unread_count': count}
    return {}
