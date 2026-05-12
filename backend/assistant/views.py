from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Car, CarIssue, MaintenanceTip, WarningLight, ServiceHistory
from .serializers import (
    CarSerializer, CarIssueSerializer,
    MaintenanceTipSerializer, WarningLightSerializer, ServiceHistorySerializer,
)
from .chatbot import process_message


class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.prefetch_related('service_history').all()
    serializer_class = CarSerializer
    search_fields = ['car_number', 'owner_name', 'brand', 'model_name']
    filterset_fields = ['fuel_type', 'registration_year']
    ordering_fields = ['car_number', 'registration_year']

    def retrieve(self, request, *args, **kwargs):
        # Also support lookup by car_number in the URL
        pk = kwargs.get('pk')
        if not pk.isdigit():
            try:
                car = Car.objects.get(car_number__iexact=pk)
                return Response(CarSerializer(car).data)
            except Car.DoesNotExist:
                return Response({'error': 'Car not found.'}, status=404)
        return super().retrieve(request, *args, **kwargs)


class CarIssueViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CarIssue.objects.all()
    serializer_class = CarIssueSerializer
    search_fields = ['issue_name', 'symptoms', 'keywords']


class MaintenanceTipViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = MaintenanceTip.objects.all()
    serializer_class = MaintenanceTipSerializer
    search_fields = ['topic', 'keywords']


class WarningLightViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = WarningLight.objects.all()
    serializer_class = WarningLightSerializer
    search_fields = ['light_name', 'keywords']
    filterset_fields = ['severity']


class ServiceHistoryViewSet(viewsets.ModelViewSet):
    queryset = ServiceHistory.objects.select_related('car').all()
    serializer_class = ServiceHistorySerializer
    filterset_fields = ['car']
    ordering_fields = ['service_date']


@api_view(['POST'])
def chat(request):
    """
    POST /api/chat/
    Body: { "message": "my car is overheating" }
    """
    message = request.data.get('message', '').strip()
    if not message:
        return Response(
            {'error': 'message field is required.'},
            status=status.HTTP_400_BAD_REQUEST,
        )

    result = process_message(message)
    return Response(result, status=status.HTTP_200_OK)


@api_view(['GET'])
def suggestions(request):
    """GET /api/suggestions/ — starter prompt chips shown in the UI."""
    return Response({
        'suggestions': [
            'TN09AB1234',
            'My car is overheating',
            'Car not starting',
            'What does check engine light mean?',
            'How to improve mileage?',
            'When to change engine oil?',
            'What is battery warning light?',
            'Tell me about car insurance',
            'My brakes are making noise',
            'How to check tyre pressure?',
        ]
    })
