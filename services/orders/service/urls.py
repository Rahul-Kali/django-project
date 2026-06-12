import os

from django.http import JsonResponse
from django.urls import path


ORDERS = [
    {"id": 1001, "user_id": 1, "product_id": 1, "status": "paid"},
    {"id": 1002, "user_id": 2, "product_id": 2, "status": "processing"},
]


def health(_request):
    return JsonResponse({
        "status": "ok",
        "service": "orders-service",
        "pod": os.environ.get("POD_NAME", "local"),
    })


def pods(_request):
    return JsonResponse({
        "service": "orders-service",
        "pod": os.environ.get("POD_NAME", "local"),
        "namespace": os.environ.get("POD_NAMESPACE", "local"),
        "wanted_pods": int(os.environ.get("WANTED_PODS", "1")),
    })


def orders(_request):
    return JsonResponse({"service": "orders-service", "items": ORDERS})


urlpatterns = [
    path("health/", health),
    path("api/orders/", orders),
    path("api/orders/pods/", pods),
]
