
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import UserRole, Role
from permissions.utils import has_permission

class AssignRoleView(APIView):
    def post(self, request):
        if not has_permission(request.user, "roles", "assign"):
            return Response(status=403)

        UserRole.objects.create(
            user_id=request.data["user_id"],
            role_id=request.data["role_id"]
        )
        return Response({"message": "role assigned"})
