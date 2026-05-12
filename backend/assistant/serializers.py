from rest_framework import serializers
from .models import Car, CarIssue, MaintenanceTip, WarningLight, ServiceHistory


class ServiceHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceHistory
        fields = ['id', 'service_date', 'odometer_reading', 'notes', 'next_service_due']


class CarSerializer(serializers.ModelSerializer):
    service_history = ServiceHistorySerializer(many=True, read_only=True)

    class Meta:
        model = Car
        fields = [
            'id', 'car_number', 'owner_name', 'model_name', 'brand',
            'fuel_type', 'registration_year', 'insurance_expiry',
            'pollution_expiry', 'service_history',
        ]


class CarIssueSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarIssue
        fields = ['id', 'issue_name', 'symptoms', 'possible_causes', 'solutions', 'keywords']


class MaintenanceTipSerializer(serializers.ModelSerializer):
    class Meta:
        model = MaintenanceTip
        fields = ['id', 'topic', 'answer', 'keywords']


class WarningLightSerializer(serializers.ModelSerializer):
    severity_display = serializers.CharField(source='get_severity_display', read_only=True)

    class Meta:
        model = WarningLight
        fields = ['id', 'light_name', 'meaning', 'severity', 'severity_display',
                  'recommended_action', 'keywords']
