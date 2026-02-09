from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsSelfOrAdmin(BasePermission):
    """
    Доступ:
    - Admin → полный
    - Пользователь → только к себе
    """

    def has_object_permission(self, request, view, obj):

        # Admin полный доступ
        if request.user.is_staff or request.user.is_superuser:
            return True

        # Чтение / изменение только своего профиля
        return obj.id == request.user.id
