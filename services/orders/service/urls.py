from django.http import JsonResponse
from django.urls import path


ORDERS = [
    {"id": 1001, "user_id": 1, "product_id": 1, "status": "paid"},
    {"id": 1002, "user_id": 2, "product_id": 2, "status": "processing"},
]


def health(_request):
    return JsonResponse({"status": "ok", "service": "orders-service"})


def orders(_request):
    return JsonResponse({"service": "orders-service", "items": ORDERS})


urlpatterns = [
    path("health/", health),
    path("api/orders/", orders),
]

