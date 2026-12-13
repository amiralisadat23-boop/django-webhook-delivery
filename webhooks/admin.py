from django.contrib import admin
from .models import WebhookEndpoint, WebhookEvent, DeliveryAttempt
admin.site.register(WebhookEndpoint)
admin.site.register(WebhookEvent)
admin.site.register(DeliveryAttempt)
