from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import WebhookEndpoint, DeliveryAttempt
from .serializers import EndpointSerializer, EndpointCreateSerializer, EventSerializer, DeliverySerializer
from .tasks import deliver_event
class EndpointListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self): return WebhookEndpoint.objects.filter(owner=self.request.user)
    def get_serializer_class(self): return EndpointCreateSerializer if self.request.method == "POST" else EndpointSerializer
    def perform_create(self, serializer): serializer.save(owner=self.request.user)
class EndpointDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = EndpointSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self): return WebhookEndpoint.objects.filter(owner=self.request.user)
class EventEmitView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        serializer = EventSerializer(data=request.data); serializer.is_valid(raise_exception=True)
        event = serializer.save()
        endpoints = WebhookEndpoint.objects.filter(owner=request.user, is_active=True)
        for endpoint in endpoints:
            if not endpoint.event_types or event.event_type in endpoint.event_types:
                deliver_event.delay(event.id, endpoint.id)
        return Response(EventSerializer(event).data, status=status.HTTP_202_ACCEPTED)
class DeliveryListView(generics.ListAPIView):
    serializer_class = DeliverySerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self): return DeliveryAttempt.objects.filter(endpoint__owner=self.request.user).select_related("event","endpoint")
