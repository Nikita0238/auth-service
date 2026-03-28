
from users.models import User
from .jwt import decode_token

class AuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.user = None
        auth = request.headers.get("Authorization")
        if auth:
            try:
                token = auth.split()[1]
                data = decode_token(token)
                request.user = User.objects.get(id=data["user_id"])
            except:
                pass
        return self.get_response(request)
