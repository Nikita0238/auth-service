
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import User
from auth.jwt import generate_token

class RegisterView(APIView):
    def post(self, request):
        user = User(
            email=request.data["email"],
            first_name=request.data["first_name"],
            last_name=request.data["last_name"]
        )
        user.set_password(request.data["password"])
        user.save()
        return Response({"message": "created"})

class LoginView(APIView):
    def post(self, request):
        user = User.objects.get(email=request.data["email"])
        if not user.check_password(request.data["password"]):
            return Response(status=401)
        return Response({"token": generate_token(user)})

class LogoutView(APIView):
    def post(self, request):
        return Response({"message": "logout success"})

class UpdateUserView(APIView):
    def put(self, request):
        user = request.user
        user.first_name = request.data.get("first_name", user.first_name)
        user.last_name = request.data.get("last_name", user.last_name)
        user.save()
        return Response({"message": "updated"})

class DeleteUserView(APIView):
    def delete(self, request):
        request.user.is_active = False
        request.user.save()
        return Response({"message": "deleted"})
