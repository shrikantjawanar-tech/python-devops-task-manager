pipeline {
    agent any

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
    }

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

        stage('Deploy to AWS EC2') {
            steps {
                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'ec2-deploy-key',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    )
                ]) {
                    powershell '''
                        $ErrorActionPreference = "Stop"

                        $identity = [System.Security.Principal.WindowsIdentity]::GetCurrent()
                        $sid = $identity.User.Value

                        Write-Host "Fixing SSH key permissions..."

                        icacls.exe "$env:SSH_KEY" /grant:r "*${sid}:(F)"
                        if ($LASTEXITCODE -ne 0) { exit 1 }

                        icacls.exe "$env:SSH_KEY" /inheritance:r
                        if ($LASTEXITCODE -ne 0) { exit 1 }

                        icacls.exe "$env:SSH_KEY" /remove:g "*S-1-5-32-545"
                        if ($LASTEXITCODE -ne 0) { exit 1 }

                        Write-Host "Deploying application to AWS EC2..."

                        $commit = (git rev-parse HEAD).Trim()
                        if ($LASTEXITCODE -ne 0) { exit 1 }

                        $remoteCommand = "cd /home/ubuntu/python-devops-task-manager && git fetch origin main && git merge --ff-only $commit && test `$(git rev-parse HEAD) = $commit && venv/bin/python -m pip install -r requirements.txt && sudo -n systemctl restart taskmanager && systemctl is-active taskmanager"

                        ssh.exe -o BatchMode=yes -o StrictHostKeyChecking=yes -o IdentitiesOnly=yes -i "$env:SSH_KEY" "$($env:SSH_USER)@13.204.252.29" $remoteCommand

                        if ($LASTEXITCODE -ne 0) { exit 1 }

                        Write-Host "AWS deployment completed successfully."
                    '''
                }
            }
        }

        stage('Verify Deployment') {
            steps {
                powershell '''
                    $ErrorActionPreference = "Stop"

                    Start-Sleep -Seconds 5

                    $response = Invoke-WebRequest -Uri "http://13.204.252.29" -UseBasicParsing -TimeoutSec 30

                    Write-Host "HTTP Status:" $response.StatusCode

                    if ($response.StatusCode -ne 200) {
                        exit 1
                    }

                    Write-Host "Application is running successfully."
                '''
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'CI/CD Pipeline failed. Check console output.'
        }
    }
}