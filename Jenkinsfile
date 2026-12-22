pipeline {
    agent any

    stages {
        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Check Python') {
            steps {
                bat 'python --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'python -m pytest -v'
            }
        }

        stage('Test AWS SSH') {
            steps {
                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'ec2-deploy-key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {
                    bat '''
                        @echo off

                        echo Fixing SSH key permissions...

                        icacls "%SSH_KEY%" /grant:r "%USERDOMAIN%\\%USERNAME%:(F)"
                        if errorlevel 1 exit /b 1

                        icacls "%SSH_KEY%" /inheritance:r
                        if errorlevel 1 exit /b 1

                        icacls "%SSH_KEY%" /remove:g "*S-1-5-32-545"
                        if errorlevel 1 exit /b 1

                        echo Testing AWS EC2 connection...

                        ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o IdentitiesOnly=yes -i "%SSH_KEY%" %SSH_USER%@13.204.252.29 "whoami"
                    '''
                }
            }
        }
    }
}