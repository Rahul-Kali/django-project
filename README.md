# Django Microservices on Docker Compose and Minikube

This project contains three small Django API services:

- `catalog-service`: handles `/api/products` and `/api/categories`
- `orders-service`: handles `/api/orders`
- `users-service`: handles `/api/users`

It includes:

- Dockerfiles for each service
- Docker Compose for local development
- Minikube image build scripts
- Kubernetes deployments, services, and ingress
- Verification scripts for local and Kubernetes deployments
- Jenkins pipeline and local Jenkins service

## Prerequisites

- Docker
- Docker Compose
- Minikube
- kubectl
- PowerShell on Windows, or Bash on macOS/Linux/WSL

For ingress in Minikube:

```bash
minikube addons enable ingress
```

## Run Locally With Docker Compose

```bash
docker compose up --build
```

Then test:

```bash
curl http://localhost:8001/api/products/
curl http://localhost:8001/api/categories/
curl http://localhost:8002/api/orders/
curl http://localhost:8003/api/users/
```

Or on PowerShell:

```powershell
.\scripts\verify-compose.ps1
```

## Run Jenkins Locally

Jenkins is included in Docker Compose:

```bash
docker compose up -d jenkins
```

Open Jenkins at:

```text
http://localhost:8080
```

The initial admin password is inside the Jenkins container:

```bash
docker exec django-jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

Create a Pipeline job that points to this repository and uses the root `Jenkinsfile`.

The included pipeline validates the Django files, validates the Kubernetes manifests, runs the Minikube image build commands directly in the `Jenkinsfile`, deploys with `kubectl apply -k k8s`, waits for rollout, and verifies the ingress APIs. It supports Linux and Windows Jenkins agents.

Your Jenkins agent needs access to:

- Docker
- Minikube
- kubectl
- Python 3

The Compose Jenkins container is a basic Jenkins server. For a production-style setup, use a Jenkins agent image or host agent that already has Docker, Minikube, kubectl, and Python installed.

## Build Images Inside Minikube

PowerShell:

```powershell
.\scripts\minikube-build.ps1
```

Bash:

```bash
./scripts/minikube-build.sh
```

The scripts configure Docker to use Minikube's Docker daemon, then build:

- `catalog-service:local`
- `orders-service:local`
- `users-service:local`

## Deploy to Kubernetes

```bash
kubectl apply -k k8s
```

Check status:

```bash
kubectl get pods,svc,ingress -n django-microservices
```

## Verify Kubernetes Deployment

PowerShell:

```powershell
.\scripts\verify-k8s.ps1
```

If you use the Minikube Docker driver on Windows and ingress is not reachable through `minikube ip`, start a second Administrator PowerShell and run:

```powershell
minikube tunnel
```

Then verify through localhost:

```powershell
.\scripts\verify-k8s.ps1 -IngressIp 127.0.0.1
```

Bash:

```bash
./scripts/verify-k8s.sh
```

Or with an explicit ingress IP:

```bash
./scripts/verify-k8s.sh 127.0.0.1
```

By default, the verification scripts use `minikube ip` and the ingress host `django.local`.

If DNS is not configured for `django.local`, the scripts still work by passing the `Host` header directly to the Minikube IP.

## Ingress Routes

The ingress exposes a single host, `django.local`, and routes multiple API paths:

| Path | Kubernetes service |
| --- | --- |
| `/api/products/` | `catalog-service:8000` |
| `/api/categories/` | `catalog-service:8000` |
| `/api/catalog/pods/` | `catalog-service:8000` |
| `/api/orders/` | `orders-service:8000` |
| `/api/orders/pods/` | `orders-service:8000` |
| `/api/users/` | `users-service:8000` |
| `/api/users/pods/` | `users-service:8000` |

This demonstrates multiple APIs pointing to one service, while the project still contains multiple independently deployable services.

The same API paths are defined in the Django program files and in the ingress:

- `services/catalog/service/urls.py` and `k8s/ingress.yaml`: `/api/products/`, `/api/categories/`, `/api/catalog/pods/`
- `services/orders/service/urls.py` and `k8s/ingress.yaml`: `/api/orders/`, `/api/orders/pods/`
- `services/users/service/urls.py` and `k8s/ingress.yaml`: `/api/users/`, `/api/users/pods/`

The Django containers, Kubernetes Services, and ingress backends all use port `8000`.

Each Kubernetes Deployment requests `2` pods with `replicas: 2`. The pod-info APIs return `wanted_pods`, `pod`, and `namespace`, using Kubernetes environment variables from the downward API.

## Project Layout

```text
services/
  catalog/
  orders/
  users/
k8s/
  namespace.yaml
  catalog.yaml
  orders.yaml
  users.yaml
  ingress.yaml
scripts/
  minikube-build.ps1
  minikube-build.sh
  verify-compose.ps1
  verify-k8s.ps1
  verify-k8s.sh
docker-compose.yml
Jenkinsfile
```
