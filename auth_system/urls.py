
from django.urls import path
from users.views import *
from api.views import *
from permissions.views import *

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('logout/', LogoutView.as_view()),
    path('update/', UpdateUserView.as_view()),
    path('delete/', DeleteUserView.as_view()),
    path('orders/', OrdersView.as_view()),
    path('assign-role/', AssignRoleView.as_view()),
]
