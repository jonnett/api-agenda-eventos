from rest_framework import permissions


class EsOrganizadorOSoloLectura(permissions.BasePermission):
    """Cualquiera puede leer un evento; solo su organizador puede modificarlo o eliminarlo."""

    message = "Solo el organizador del evento puede modificarlo o eliminarlo."

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.organizador_id == request.user.id
