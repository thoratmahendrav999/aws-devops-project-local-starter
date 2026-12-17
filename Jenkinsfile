pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Source code is available in workspace'
                bat 'git --version'
            }
        }

        stage('Python Version') {
            steps {
                bat 'python --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r application\\requirements.txt'
                bat 'python -m pip install pytest'
            }
        }

        stage('Test') {
            steps {
                bat 'python -m pytest tests -v'
            }
        }

        stage('Build') {
            steps {
                echo 'Flask application build completed'
            }
        }
    }

    post {
        success {
            echo 'CI Pipeline completed successfully!'
        }
        failure {
            echo 'CI Pipeline failed. Check Console Output.'
        }
    }
}