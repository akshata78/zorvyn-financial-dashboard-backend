from rest_framework.permissions import BasePermission, SAFE_METHODS


class RoleBasedRecordPermission(BasePermission):
    def has_permission(self, request, view):
        user = request.user

        if not user.is_authenticated or not user.is_active:
            return False

        role = user.role.strip().lower()

        
        if role == "admin":
            return True

        
        if role in ["analyst", "viewer"]:
            return request.method in SAFE_METHODS

        return False