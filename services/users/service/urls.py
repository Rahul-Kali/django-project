from django.http import JsonResponse
from django.urls import path


USERS = [
    {"id": 1, "name": "Asha", "role": "buyer"},
    {"id": 2, "name": "Rahul", "role": "seller"},
]


def health(_request):
    return JsonResponse({"status": "ok", "service": "users-service"})


def users(_request):
    return JsonResponse({"service": "users-service", "items": USERS})


urlpatterns = [
    path("health/", health),
    path("api/users/", users),
]

