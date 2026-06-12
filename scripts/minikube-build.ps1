$ErrorActionPreference = "Stop"

Write-Host "Pointing Docker CLI at Minikube's Docker daemon..."
& minikube docker-env --shell powershell | Invoke-Expression

Write-Host "Building catalog-service:local inside Minikube..."
docker build -t catalog-service:local .\services\catalog

Write-Host "Building orders-service:local inside Minikube..."
docker build -t orders-service:local .\services\orders

Write-Host "Building users-service:local inside Minikube..."
docker build -t users-service:local .\services\users

Write-Host "Done. Deploy with: kubectl apply -k k8s"

