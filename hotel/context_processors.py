from .models import Notification

def unread_notifications_count(request):
    if request.user.is_authenticated and (hasattr(request.user, 'employee_profile') or request.user.is_superuser):
        count = Notification.objects.filter(is_read=False).count()
    else:
        count = 0
    return {'unread_notifications_count': count}
