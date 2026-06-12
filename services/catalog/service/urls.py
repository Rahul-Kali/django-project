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
    return JsonResponse({"status": "ok", "service": "catalog-service"})


def products(_request):
    return JsonResponse({"service": "catalog-service", "items": PRODUCTS})


def categories(_request):
    return JsonResponse({"service": "catalog-service", "items": CATEGORIES})


urlpatterns = [
    path("health/", health),
    path("api/products/", products),
    path("api/categories/", categories),
]

