
from .models import UserRole, RolePermission

def has_permission(user, resource, action):
    roles = UserRole.objects.filter(user=user)
    for role in roles:
        if RolePermission.objects.filter(
            role=role.role,
            resource__name=resource,
            permission__action=action
        ).exists():
            return True
    return False
