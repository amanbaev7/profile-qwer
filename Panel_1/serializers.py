from rest_framework import serializers
from .models import PanelDevice, DeviceObservationCenter 

class PanelDeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = PanelDevice
        fields = '__all__'

class DeviceObservationCenterSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeviceObservationCenter
        fields = '__all__'  

