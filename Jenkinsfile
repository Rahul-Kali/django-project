pipeline {
    agent any

    environment {
        NAMESPACE = 'django-microservices'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Validate Django Sources') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'python3 -m compileall services'
                    } else {
                        powershell '''
                            if (Get-Command python -ErrorAction SilentlyContinue) {
                                python -m compileall services
                            } elseif (Get-Command py -ErrorAction SilentlyContinue) {
                                py -3 -m compileall services
                            } else {
                                throw "Python 3 is required on the Jenkins agent."
                            }
                        '''
                    }
                }
            }
        }

        stage('Validate Kubernetes Manifests') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'kubectl kustomize k8s > /tmp/django-microservices-rendered.yaml'
                    } else {
                        powershell 'kubectl kustomize k8s | Out-File -Encoding utf8 $env:TEMP\\django-microservices-rendered.yaml'
                    }
                }
            }
        }

        stage('Build Images In Minikube') {
            steps {
                script {
                    if (isUnix()) {
                        sh '''
                            eval "$(minikube docker-env)"
                            docker build -t catalog-service:local ./services/catalog
                            docker build -t orders-service:local ./services/orders
                            docker build -t users-service:local ./services/users
                            docker images | grep -E "catalog-service|orders-service|users-service"
                        '''
                    } else {
                        powershell '''
                            minikube docker-env --shell powershell | Invoke-Expression
                            docker build -t catalog-service:local .\\services\\catalog
                            docker build -t orders-service:local .\\services\\orders
                            docker build -t users-service:local .\\services\\users
                            docker images | Select-String "catalog-service|orders-service|users-service"
                        '''
                    }
                }
            }
        }

        stage('Deploy To Kubernetes') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'kubectl apply -k k8s'
                        sh 'kubectl rollout status deployment/catalog-service -n $NAMESPACE --timeout=120s'
                        sh 'kubectl rollout status deployment/orders-service -n $NAMESPACE --timeout=120s'
                        sh 'kubectl rollout status deployment/users-service -n $NAMESPACE --timeout=120s'
                    } else {
                        powershell '''
                            kubectl apply -k k8s
                            kubectl rollout status deployment/catalog-service -n $env:NAMESPACE --timeout=120s
                            kubectl rollout status deployment/orders-service -n $env:NAMESPACE --timeout=120s
                            kubectl rollout status deployment/users-service -n $env:NAMESPACE --timeout=120s
                        '''
                    }
                }
            }
        }

        stage('Verify Deployment') {
            steps {
                script {
                    if (isUnix()) {
                       sh '''
                       chmod +x scripts/verify-k8s.sh
                       ./scripts/verify-k8s.sh
                       '''
                    } else {
                        powershell '.\\scripts\\verify-k8s.ps1'
                    }
                }
            }
        }
    }

    post {
        always {
            script {
                if (isUnix()) {
                    sh 'kubectl get pods,svc,ingress -n $NAMESPACE || true'
                } else {
                    powershell 'kubectl get pods,svc,ingress -n $env:NAMESPACE; exit 0'
                }
            }
        }
    }
}
