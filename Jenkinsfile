
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install') {
            steps {
                sh 'python -m venv myvenv'
                sh 'source myvenv/bin/activate && pip install -r requirements.txt'
            }
        }

        stage('Run tests') {
            steps {
                sh 'source myvenv/bin/activate && python -m pip install pytest'
                sh 'source myvenv/bin/activate && pytest -q || true'
            }
        }
    }
}
