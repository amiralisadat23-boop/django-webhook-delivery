from django.urls import path
from .views import EndpointListCreateView, EndpointDetailView, EventEmitView, DeliveryListView
urlpatterns = [
    path("endpoints/", EndpointListCreateView.as_view(), name="endpoint-list"),
    path("endpoints/<int:pk>/", EndpointDetailView.as_view(), name="endpoint-detail"),
    path("events/", EventEmitView.as_view(), name="event-emit"),
    path("deliveries/", DeliveryListView.as_view(), name="delivery-list"),
]
