param(
    [string]$IngressIp = ""
)

$ErrorActionPreference = "Stop"

if ([string]::IsNullOrWhiteSpace($IngressIp)) {
    $IngressIp = minikube ip
}

$headers = @{ Host = "django.local" }
$paths = @(
    "/api/products/",
    "/api/categories/",
    "/api/catalog/pods/",
    "/api/orders/",
    "/api/orders/pods/",
    "/api/users/",
    "/api/users/pods/"
)

Write-Host "Cluster objects:"
kubectl get pods,svc,ingress -n django-microservices

foreach ($path in $paths) {
    $url = "http://$IngressIp$path"
    Write-Host "GET $url Host: django.local"
    Invoke-RestMethod -Uri $url -Headers $headers | ConvertTo-Json -Depth 10
}
