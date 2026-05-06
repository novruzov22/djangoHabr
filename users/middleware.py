from django.shortcuts import redirect

class BanMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated and hasattr(request.user, "is_banned"):
            if request.user.is_banned:
                allowed_paths = ["/banned/", "/logout/"]
                if request.path not in allowed_paths:
                    return redirect("banned")

        return self.get_response(request)