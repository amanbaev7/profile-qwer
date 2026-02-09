from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import User
from .serializers import UserSerializer, UserCreateSerializer
from .permissions import IsSelfOrAdmin


class UserViewSet(viewsets.ModelViewSet):

    queryset = User.objects.all()

    # --- Queryset control ---

    def get_queryset(self):

        user = self.request.user

        if user.is_staff:
            return User.objects.all()

        return User.objects.filter(pk=user.pk)

    # --- Serializers ---

    def get_serializer_class(self):

        if self.action == 'create':
            return UserCreateSerializer

        return UserSerializer

    # --- Permissions ---

    def get_permissions(self):

        if self.action == 'create':
            return [AllowAny()]

        if self.action in [
            'retrieve',
            'update',
            'partial_update',
            'destroy'
        ]:
            return [IsAuthenticated(), IsSelfOrAdmin()]

        return [IsAuthenticated()]

    # --- Self profile ---

    @action(
        detail=False,
        methods=['get'],
        permission_classes=[IsAuthenticated]
    )
    def me(self, request):

        serializer = self.get_serializer(request.user)
        return Response(serializer.data)
