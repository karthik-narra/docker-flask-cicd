pipeline {
    agent any

    options {
        skipDefaultCheckout()
    }

    environment {
        IMAGE_NAME = 'karthiknarra/my-flask-app'
        IMAGE_TAG = "build-${BUILD_NUMBER}"
        CONTAINER_NAME = 'flask-cicd'
    }

    stages {

        stage('Checkout Source Code') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'docker run --rm -v "%WORKSPACE%:/app" -w /app python:3.12-slim pip install --target /app/.ci-deps -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'docker run --rm -v "%WORKSPACE%:/app" -w /app -e PYTHONPATH=/app/.ci-deps python:3.12-slim python -m unittest -v test_app'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t %IMAGE_NAME%:%IMAGE_TAG% .'
            }
        }

        stage('Push Docker Image') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_TOKEN'
                    )
                ]) {
                    powershell '''
                        $env:DOCKER_TOKEN | docker login -u $env:DOCKER_USER --password-stdin
                        if ($LASTEXITCODE -ne 0) {
                            throw "Docker login failed"
                        }

                        docker push "$($env:IMAGE_NAME):$($env:IMAGE_TAG)"
                        if ($LASTEXITCODE -ne 0) {
                            throw "Docker push failed"
                        }
                    '''
                }
            }
        }

        stage('Run Updated Container') {
            steps {
                bat 'docker compose down'
                bat 'docker rm -f %CONTAINER_NAME% >nul 2>&1 || ver >nul'
                bat 'docker run -d -p 5000:5000 --name %CONTAINER_NAME% -e APP_NAME="Jenkins CI/CD App" %IMAGE_NAME%:%IMAGE_TAG%'
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check console output.'
        }
    }
}