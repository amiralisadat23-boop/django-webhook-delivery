import json
import requests
from celery import shared_task
from django.utils import timezone
from .models import WebhookEndpoint, WebhookEvent, DeliveryAttempt
from .signing import sign_payload
@shared_task(bind=True, max_retries=5)
def deliver_event(self, event_id, endpoint_id):
    event = WebhookEvent.objects.get(pk=event_id)
    endpoint = WebhookEndpoint.objects.get(pk=endpoint_id, is_active=True)
    delivery, _ = DeliveryAttempt.objects.get_or_create(endpoint=endpoint, event=event)
    delivery.attempt_number += 1
    body = json.dumps({"id":event.id,"type":event.event_type,"created_at":event.created_at.isoformat(),"data":event.payload}, separators=(",",":")).encode()
    try:
        response = requests.post(endpoint.url, data=body, timeout=10, headers={"Content-Type":"application/json","X-Webhook-Event":event.event_type,"X-Webhook-Signature":sign_payload(endpoint.secret, body)})
        delivery.response_code = response.status_code
        delivery.response_body = response.text[:4000]
        if 200 <= response.status_code < 300:
            delivery.status = DeliveryAttempt.Status.SUCCESS
            delivery.delivered_at = timezone.now()
            delivery.error = ""
        else:
            delivery.status = DeliveryAttempt.Status.FAILED
            delivery.error = f"HTTP {response.status_code}"
            delivery.save()
            raise self.retry(countdown=min(3600, 2 ** delivery.attempt_number))
    except requests.RequestException as exc:
        delivery.status = DeliveryAttempt.Status.FAILED
        delivery.error = str(exc)[:1000]
        delivery.save()
        raise self.retry(exc=exc, countdown=min(3600, 2 ** delivery.attempt_number))
    delivery.save()
    return delivery.status
