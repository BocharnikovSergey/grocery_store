from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    """
    Доступно только владельцу.
    """

    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        return (
            request.user
            and request.user.is_authenticated
            and obj.user == request.user
        )
