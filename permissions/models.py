
from django.db import models

class Role(models.Model):
    name = models.CharField(max_length=50)

class Resource(models.Model):
    name = models.CharField(max_length=50)

class Permission(models.Model):
    action = models.CharField(max_length=50)

class UserRole(models.Model):
    user = models.ForeignKey('users.User', on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

class RolePermission(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE)
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)
