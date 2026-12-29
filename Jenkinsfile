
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
                bat '"C:\\Users\\jhonm\\AppData\\Local\\Programs\\Python\\Python310\\python.exe" -m venv myvenv'

                bat 'myvenv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Run tests') {
            steps {
                bat 'myvenv\\Scripts\\python.exe -m pip install pytest'

                bat 'myvenv\\Scripts\\python.exe -m pytest -q'
            }
        }
    }
}

