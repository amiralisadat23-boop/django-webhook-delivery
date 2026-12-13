from rest_framework import serializers
from .models import WebhookEndpoint, WebhookEvent, DeliveryAttempt
class EndpointSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebhookEndpoint
        fields = ["id","name","url","secret","event_types","is_active","created_at"]
        read_only_fields = ["id","secret","created_at"]
class EndpointCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebhookEndpoint
        fields = ["name","url","event_types"]
class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = WebhookEvent
        fields = ["id","event_type","payload","created_at"]
        read_only_fields = ["id","created_at"]
class DeliverySerializer(serializers.ModelSerializer):
    class Meta:
        model = DeliveryAttempt
        fields = ["id","endpoint","event","status","attempt_number","response_code","response_body","error","next_retry_at","delivered_at","created_at"]
