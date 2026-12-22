pipeline {
    agent any

    options {
        skipDefaultCheckout()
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

        stage('Test AWS SSH') {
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

                        Write-Host "Identifying Jenkins service account..."

                        $identity = [System.Security.Principal.WindowsIdentity]::GetCurrent()
                        $sid = $identity.User.Value

                        Write-Host "Running as: $($identity.Name)"

                        Write-Host "Fixing SSH key permissions..."

                        icacls.exe "$env:SSH_KEY" /grant:r "*${sid}:(F)"
                        if ($LASTEXITCODE -ne 0) { exit 1 }

                        icacls.exe "$env:SSH_KEY" /inheritance:r
                        if ($LASTEXITCODE -ne 0) { exit 1 }

                        icacls.exe "$env:SSH_KEY" /remove:g "*S-1-5-32-545"
                        if ($LASTEXITCODE -ne 0) { exit 1 }

                        Write-Host "Testing AWS EC2 connection..."

                        ssh.exe -o BatchMode=yes -o StrictHostKeyChecking=yes -o IdentitiesOnly=yes -i "$env:SSH_KEY" "$($env:SSH_USER)@13.204.252.29" "whoami"

                        exit $LASTEXITCODE
                    '''
                }
            }
        }
    }
}