pipeline {
  agent any

  environment {
    APP_URL = 'http://localhost'
    PYTEST = '/opt/selenium-venv/bin/pytest'
  }

  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Build') {
      steps { sh 'docker compose build' }
    }
    stage('Deploy') {
      steps { sh 'docker compose up -d' }
    }
    stage('Health Check') {
      steps {
        sh 'curl -sf --retry 20 --retry-delay 2 --retry-all-errors $APP_URL/api/health'
      }
    }
    stage('Selenium Tests') {
      steps { sh '$PYTEST tests -v -p no:cacheprovider --junitxml=results.xml' }
    }
  }

  post {
    always {
      junit allowEmptyResults: true, testResults: 'results.xml'
      sh 'docker compose ps'
    }
  }
}
