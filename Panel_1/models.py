from django.db import models

class PanelDevice(models.Model):
    devisename = models.CharField(max_length=255, verbose_name='Имя ноутбука')
    devise_id = models.CharField(max_length=255, verbose_name='ID ноутбука')
    device_code = models.CharField(max_length=255, verbose_name='ID devise')
    is_educational = models.BooleanField(default=False, verbose_name='Учебный')
    is_administrative = models.BooleanField(default=False, verbose_name='Административный')

    class Meta:
        verbose_name = 'Ноутбук'
        verbose_name_plural = 'Ноутбуки'
        ordering = ['-id']

    def __str__(self):
        return self.devisename

'''
 центыр наблюдение за ноутбуками . параметры имя ноутбука, id ноутбука, состояние (отключен, включен),
заряд батареи, время октивности, права(админ, учебный),наблюдать (доступно, не доступно)


'''
from django.db import models
from .models import PanelDevice


class DeviceObservationCenter(models.Model):

    class Status(models.TextChoices):
        ON = 'on', 'Включен'
        OFF = 'off', 'Отключен'

    class AccessLevel(models.TextChoices):
        ADMIN = 'admin', 'Административный'
        EDUCATIONAL = 'edu', 'Учебный'

    device = models.ForeignKey(
        PanelDevice,
        on_delete=models.CASCADE,
        related_name='observations',
        verbose_name='Ноутбук'
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.OFF,
        verbose_name='Состояние'
    )

    battery_level = models.PositiveSmallIntegerField(
        verbose_name='Уровень заряда батареи (%)'
    )

    active_time = models.DurationField(
        verbose_name='Время активности'
    )

    access_level = models.CharField(
        max_length=10,
        choices=AccessLevel.choices,
        verbose_name='Права доступа'
    )

    is_observable = models.BooleanField(
        default=True,
        verbose_name='Доступно для наблюдения'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Время фиксации'
    )

    class Meta:
        verbose_name = 'Центр наблюдения за устройством'
        verbose_name_plural = 'Центры наблюдения за устройствами'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.device.devisename} | {self.get_status_display()} | {self.battery_level}%"
