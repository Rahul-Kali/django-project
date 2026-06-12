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
                        sh './scripts/minikube-build.sh'
                    } else {
                        powershell '.\\scripts\\minikube-build.ps1'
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
                        sh './scripts/verify-k8s.sh'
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
