#!/usr/bin/env bash
set -euo pipefail

echo "Pointing Docker CLI at Minikube's Docker daemon..."
eval "$(minikube docker-env)"

echo "Building catalog-service:local inside Minikube..."
docker build -t catalog-service:local ./services/catalog

echo "Building orders-service:local inside Minikube..."
docker build -t orders-service:local ./services/orders

echo "Building users-service:local inside Minikube..."
docker build -t users-service:local ./services/users

echo "Done. Deploy with: kubectl apply -k k8s"

