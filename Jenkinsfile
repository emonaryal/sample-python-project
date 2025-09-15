pipeline {
    agent any
    environment {
        PROJECT_NAME = "SamplePythonProject"
    }
    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out source code from Git repository...'
                git url: 'https://github.com/username/sample-python-project.git', branch: 'main'
            }
        }
        stage('Setup Environment') {
            steps {
                echo 'Setting up Python virtual environment...'
                sh 'python -m venv venv'
                sh '. venv/bin/activate && pip install -r requirements.txt'
            }
        }
        stage('Test') {
            steps {
                echo 'Running Python unit tests...'
                sh '. venv/bin/activate && python -m unittest discover -s tests'
            }
        }
        stage('Deploy') {
            steps {
                echo 'Deploying application (simulation)...'
                sh 'echo "Deployment completed successfully!"'
            }
        }
    }
    post {
        success {
            echo 'Pipeline completed successfully.'
        }
        failure {
            echo 'Pipeline failed. Please check the logs.'
        }
    }
}
