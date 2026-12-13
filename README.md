# Django Webhook Delivery

Django REST Framework backend for endpoint management and asynchronous, signed webhook delivery.

## Features
- Per-user webhook endpoint CRUD and event subscriptions.
- HMAC-SHA256 signatures in `X-Webhook-Signature`.
- Celery/Redis background delivery with exponential retry backoff.
- Delivery history with response status, response body excerpt, and error details.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations webhooks
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Start Redis, then run a worker:
```bash
celery -A config worker -l info
```
Create a DRF token in Django admin or via Django shell and send `Authorization: Token <token>`.

## Endpoints
- `GET/POST /api/v1/endpoints/` — list/create endpoints.
- `GET/PATCH/DELETE /api/v1/endpoints/{id}/` — manage an endpoint.
- `POST /api/v1/events/` — create an event and enqueue matching deliveries.
- `GET /api/v1/deliveries/` — inspect delivery history.

## Production security checklist
Validate callback URLs against SSRF and private-network access, allow HTTPS only, encrypt endpoint secrets at rest, add idempotency and dead-letter handling, bound response storage, restrict outbound networking, and add tests/monitoring. This is a starter project and has not been runtime-tested.
