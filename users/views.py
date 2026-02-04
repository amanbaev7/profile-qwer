from rest_framework import viewsets
from drf_spectacular.utils import extend_schema, extend_schema_view
from .models import User
from .serializers import UserSerializer, UserCreateSerializer

# @extend_schema_view(
#     list=extend_schema(summary="Список всех пользователей", tags=['Пользователи']),
#     create=extend_schema(summary="Регистрация нового пользователя", tags=['Пользователи']),
#     retrieve=extend_schema(summary="Профиль конкретного пользователя", tags=['Пользователи']),
#     update=extend_schema(summary="Полное обновление данных", tags=['Пользователи']),
#     partial_update=extend_schema(summary="Частичное изменение профиля", tags=['Пользователи']),
#     destroy=extend_schema(summary="Удалить аккаунт", tags=['Пользователи']),
# )

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()

    def get_serializer_class(self):
        return UserCreateSerializer if self.action == 'create' else UserSerializer

    # @extend_schema(
    #     tags=['Пользователи'],
    #     summary="Получить список всех пользователей", 
    #     description="Возвращает список юзеров с учетом пагинации и всех языковых полей (ru, ky, en).",
    # )
    # def list(self, request, *args, **kwargs):
    #     return super().list(request, *args, **kwargs)
