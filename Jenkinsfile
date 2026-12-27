pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            steps {
                deleteDir()
                checkout scm
                sh 'git rev-parse HEAD'
            }
        }

        stage('Test') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                    .venv/bin/python -m unittest discover -s tests -v
                '''
            }
        }

        stage('Package') {
            steps {
                sh '''
                    python3 scripts/pack.py
                    python3 -m zipfile -l dist/function.zip
                '''
            }
        }

        stage('Terraform') {
            steps {
                sh '''
                    docker rm -f ea2-jenkins-floci 2>/dev/null || true

                    docker run -d \
                      --name ea2-jenkins-floci \
                      --network ea2-jenkins-ci \
                      --network-alias floci \
                      -e FLOCI_HOSTNAME=floci \
                      -e FLOCI_SERVICES_DOCKER_NETWORK=ea2-jenkins-ci \
                      -v /var/run/docker.sock:/var/run/docker.sock \
                      floci/floci@sha256:5ee85db604c4aa74ac76e07ea5cc83086f37bb472bf3dbb97e34019e48efae9c

                    curl --fail --retry 30 --retry-all-errors --retry-delay 2 --max-time 5 http://floci:4566/_floci/health

                    terraform -chdir=terraform init -input=false
                    terraform -chdir=terraform validate
                    terraform -chdir=terraform plan -out=ea2.tfplan
                    terraform -chdir=terraform apply -input=false ea2.tfplan
                    terraform -chdir=terraform output
                '''
            }
        }

        stage('Build Docker') {
            steps {
                sh 'DOCKER_BUILDKIT=0 docker build -t ea2-jenkins-frontend:1.0 .'
            }
        }

        stage('Deploy local') {
            steps {
                sh '''
                    URL=$(terraform -chdir=terraform output -raw url_container)

                    docker rm -f ea2-jenkins-frontend 2>/dev/null || true

                    docker run -d \
                      --name ea2-jenkins-frontend \
                      --network ea2-jenkins-ci \
                      --network-alias frontend \
                      -e "API_BASE_URL=$URL" \
                      ea2-jenkins-frontend:1.0

                    docker ps
                '''
            }
        }

        stage('Smoke') {
            steps {
                sh '''
                    URL=$(terraform -chdir=terraform output -raw url_container)

                    python3 scripts/smoke.py "$URL"

                    curl --fail --retry 10 --retry-all-errors --retry-delay 2 http://frontend:8080/api/health
                '''
            }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: 'dist/function.zip', fingerprint: true
        }

        always {
            sh 'docker rm -f ea2-jenkins-frontend ea2-jenkins-floci 2>/dev/null || true'
        }
    }
}