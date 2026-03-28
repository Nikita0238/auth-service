
from users.models import User
from permissions.models import *

admin = User.objects.create(email="admin@test.com", first_name="Admin", last_name="Admin")
admin.set_password("admin123")
admin.save()

user = User.objects.create(email="user@test.com", first_name="User", last_name="User")
user.set_password("user123")
user.save()

admin_role = Role.objects.create(name="admin")
user_role = Role.objects.create(name="user")

UserRole.objects.create(user=admin, role=admin_role)
UserRole.objects.create(user=user, role=user_role)

orders = Resource.objects.create(name="orders")
roles_res = Resource.objects.create(name="roles")

read = Permission.objects.create(action="read")
assign = Permission.objects.create(action="assign")

RolePermission.objects.create(role=admin_role, resource=orders, permission=read)
RolePermission.objects.create(role=admin_role, resource=roles_res, permission=assign)
RolePermission.objects.create(role=user_role, resource=orders, permission=read)
