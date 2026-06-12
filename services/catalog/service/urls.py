import os

from django.http import JsonResponse
from django.urls import path


PRODUCTS = [
    {"id": 1, "name": "Keyboard", "price": 79.0},
    {"id": 2, "name": "Monitor", "price": 249.0},
]

CATEGORIES = [
    {"id": 1, "name": "Accessories"},
    {"id": 2, "name": "Displays"},
]


def health(_request):
    return JsonResponse({
        "status": "ok",
        "service": "catalog-service",
        "pod": os.environ.get("POD_NAME", "local"),
    })


def pods(_request):
    return JsonResponse({
        "service": "catalog-service",
        "pod": os.environ.get("POD_NAME", "local"),
        "namespace": os.environ.get("POD_NAMESPACE", "local"),
        "wanted_pods": int(os.environ.get("WANTED_PODS", "1")),
    })


def products(_request):
    return JsonResponse({"service": "catalog-service", "items": PRODUCTS})


def categories(_request):
    return JsonResponse({"service": "catalog-service", "items": CATEGORIES})


urlpatterns = [
    path("health/", health),
    path("api/products/", products),
    path("api/categories/", categories),
    path("api/catalog/pods/", pods),
]
