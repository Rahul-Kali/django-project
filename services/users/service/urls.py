import os

from django.http import JsonResponse
from django.urls import path


USERS = [
    {"id": 1, "name": "Asha", "role": "buyer"},
    {"id": 2, "name": "Rahul", "role": "seller"},
]


def health(_request):
    return JsonResponse({
        "status": "ok",
        "service": "users-service",
        "pod": os.environ.get("POD_NAME", "local"),
    })


def pods(_request):
    return JsonResponse({
        "service": "users-service",
        "pod": os.environ.get("POD_NAME", "local"),
        "namespace": os.environ.get("POD_NAMESPACE", "local"),
        "wanted_pods": int(os.environ.get("WANTED_PODS", "1")),
    })


def users(_request):
    return JsonResponse({"service": "users-service", "items": USERS})


urlpatterns = [
    path("health/", health),
    path("api/users/", users),
    path("api/users/pods/", pods),
]
