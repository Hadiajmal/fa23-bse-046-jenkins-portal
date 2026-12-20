pipeline {
    agent { label 'python-agent' }

    environment {
        RECEIVER_URL = 'http://host.docker.internal:5001'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Environment') {
            steps {
                sh 'python3 --version'
                sh 'python3 -m venv venv'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh './venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                    sh './venv/bin/python -m pytest -v --json-report --json-report-file=report.json'
                }
            }
        }

        stage('Generate Report') {
            steps {
                sh './venv/bin/python generate_report.py'
            }
        }

        stage('Send Report') {
            steps {
                sh './venv/bin/python send_report.py'
            }
        }

        stage('Archive Artifacts') {
            steps {
                archiveArtifacts artifacts: 'report.json, test_report.json', allowEmptyArchive: true
            }
        }
    }
}