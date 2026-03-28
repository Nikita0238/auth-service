
from rest_framework.views import APIView
from rest_framework.response import Response
from permissions.utils import has_permission

class OrdersView(APIView):
    def get(self, request):
        if not request.user:
            return Response(status=401)
        if not has_permission(request.user, "orders", "read"):
            return Response(status=403)
        return Response({"orders": ["order1", "order2"]})
