from django.http import JsonResponse


class HealthCheckMiddleware:
    """Respond to /health before ALLOWED_HOSTS validation runs.

    Haloy's health monitor probes containers by their internal Docker IP,
    which is not included in DJANGO_ALLOWED_HOSTS.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path == "/health":
            return JsonResponse({"status": "ok"})
        return self.get_response(request)
