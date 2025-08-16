from rest_framework import permissions

class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Allow owners of the object or admin users to access it.
    """

    def has_object_permission(self, request, view, obj):
        # Admins always have permission
        if request.user.is_staff or request.user.is_superuser:
            return True
        # Otherwise, only the owner can access
        return obj.customer == request.user
