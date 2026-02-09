from rest_framework.viewsets import ModelViewSet, ViewSet
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, extend_schema_view

from .models import PanelDevice, DeviceObservationCenter
from .serializers import PanelDeviceSerializer, DeviceObservationCenterSerializer


@extend_schema_view(
    list=extend_schema(summary="Список всех устройств панели", tags=['Панель Устройств']),
    retrieve=extend_schema(summary="Детали конкретного устройства панели", tags=['Панель Устройств']),
    create=extend_schema(summary="Добавить новое устройство панели", tags=['Панель Устройств']),
    update=extend_schema(summary="Полное обновление данных устройства панели", tags=['Панель Устройств']),
    partial_update=extend_schema(summary="Частичное изменение данных устройства панели", tags=['Панель Устройств']),
    destroy=extend_schema(summary="Удалить устройство панели", tags=['Панель Устройств']),
)
class PanelDeviceViewSet(ModelViewSet):
    queryset = PanelDevice.objects.all()
    serializer_class = PanelDeviceSerializer

@extend_schema_view(
    list=extend_schema(
        summary="Список всех центров наблюдения устройств",
        tags=['Центры Наблюдения'],
    ),
    retrieve=extend_schema(
        summary="Детали конкретного центра наблюдения устройств",
        tags=['Центры Наблюдения'],
    ),
    create=extend_schema(
        summary="Добавить новый центр наблюдения устройств",
        tags=['Центры Наблюдения'],
    ),
    update=extend_schema(
        summary="Полное обновление данных центра наблюдения устройств",
        tags=['Центры Наблюдения'],
    ),
    partial_update=extend_schema(
        summary="Частичное изменение данных центра наблюдения устройств",
        tags=['Центры Наблюдения'],
    ),
    destroy=extend_schema(
        summary="Удалить центр наблюдения устройств",
        tags=['Центры Наблюдения'],
    ),
)
class DeviceObservationCenterViewSet(ModelViewSet):
    queryset = (
        DeviceObservationCenter.objects
        .select_related('device')
        .order_by('-created_at')
    )
    serializer_class = DeviceObservationCenterSerializer



@extend_schema_view(
    list=extend_schema(
        summary="Дашборд центра наблюдения",
        tags=['Dashboard'],
    )
)
class DashboardViewSet(ViewSet):
    pagination_class = None  # ОБЯЗАТЕЛЬНО

    def list(self, request):
        total = PanelDevice.objects.count()
        active = DeviceObservationCenter.objects.filter(status='on').count()
        inactive = DeviceObservationCenter.objects.filter(status='off').count()
        unavailable = DeviceObservationCenter.objects.filter(is_observable=False).count()

        return Response({
            "total_devices": total,
            "active_devices": active,
            "inactive_devices": inactive,
            "unavailable_devices": unavailable,
            "chart": {
                "on": active,
                "off": inactive,
                "unavailable": unavailable,
            }
        })
    
