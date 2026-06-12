#!/usr/bin/env bash
set -euo pipefail

INGRESS_IP="${1:-$(minikube ip)}"
PATHS=(
  "/api/products/"
  "/api/categories/"
  "/api/catalog/pods/"
  "/api/orders/"
  "/api/orders/pods/"
  "/api/users/"
  "/api/users/pods/"
)

echo "Cluster objects:"
kubectl get pods,svc,ingress -n django-microservices

for path in "${PATHS[@]}"; do
  url="http://${INGRESS_IP}${path}"
  echo "GET ${url} Host: django.local"
  curl -sS -H "Host: django.local" "${url}"
  echo
done
