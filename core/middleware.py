from django.utils import timezone
from django.contrib.auth import get_user_model

User = get_user_model()


class UpdateLastSeenMiddleware:
    """Обновление времени последнего визита"""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            User.objects.filter(pk=request.user.pk).update(
                last_seen=timezone.now(),
                status='online'
            )

        response = self.get_response(request)
        return response