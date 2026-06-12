$ErrorActionPreference = "Stop"

$checks = @(
    "http://localhost:8001/health/",
    "http://localhost:8001/api/products/",
    "http://localhost:8001/api/categories/",
    "http://localhost:8002/health/",
    "http://localhost:8002/api/orders/",
    "http://localhost:8003/health/",
    "http://localhost:8003/api/users/"
)

foreach ($url in $checks) {
    Write-Host "GET $url"
    Invoke-RestMethod -Uri $url | ConvertTo-Json -Depth 10
}

