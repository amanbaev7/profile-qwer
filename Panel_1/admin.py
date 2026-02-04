from django.contrib import admin
from .models import PanelDevice, DeviceObservationCenter


@admin.register(PanelDevice)
class PanelDeviceAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'devisename',
        'devise_id',
        'device_code',
        'is_educational',
        'is_administrative',
    )

    list_filter = (
        'is_educational',
        'is_administrative',
    )

    search_fields = (
        'devisename',
        'devise_id',
        'device_code',
    )

    ordering = ('-id',)

@admin.register(DeviceObservationCenter)
class DeviceObservationCenterAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'device',
        'status',
        'battery_level',
        'access_level',
        'is_observable',
        'created_at',
    )

    list_filter = (
        'status',
        'access_level',
        'is_observable',
    )

    search_fields = (
        'device__devisename',
        'device__devise_id',
        'device__device_code',
    )

    ordering = ('-created_at',)