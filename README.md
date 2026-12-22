# Python Task Manager – AWS DevOps CI/CD Automation

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-EC2-FF9900)
![Jenkins](https://img.shields.io/badge/Jenkins-D24939?logo=jenkins&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?logo=ubuntu&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-009639?logo=nginx&logoColor=white)

## 1. Project Overview

A full-stack task management web application developed using Python Flask and MySQL, deployed on AWS EC2 using an automated CI/CD pipeline.

This project demonstrates the end-to-end DevOps lifecycle, including application development, version control, automated testing, continuous integration, deployment automation, Linux server administration and cloud infrastructure management.

The application allows users to manage daily tasks through a simple web interface while maintaining persistent data storage using MySQL.

## 2. Application Features

- Add new tasks.
- View all existing tasks.
- Update task status from Pending to Completed.
- Delete tasks.
- Store task records persistently in MySQL.
- Access the application through a web browser.
- Deploy application updates through a Jenkins CI/CD pipeline.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML and CSS | Frontend user interface |
| MySQL | Relational database |
| Git | Version control |
| GitHub | Source code management |
| GitHub Actions | Continuous integration |
| Jenkins | CI/CD pipeline automation |
| Pytest | Automated application testing |
| AWS EC2 | Cloud application hosting |
| Ubuntu Linux | Server operating system |
| Gunicorn | WSGI application server |
| Nginx | Reverse proxy |
| Systemd | Application service management |
| SSH | Remote deployment |
| VS Code | Development environment |

## 4. Project Architecture

```text
Developer (VS Code)
        |
        | Git Push
        v
      GitHub
        |
        +----------------------+
        |                      |
        v                      v
 GitHub Actions          Jenkins Pipeline
 Automated Testing       Checkout Source Code
                         Install Dependencies
                         Run Pytest
                         Deploy via SSH
                         Verify HTTP Response
                               |
                               v
                      AWS EC2 (Ubuntu)
                               |
                      Nginx (Port 80)
                               |
                      Gunicorn (Port 8000)
                               |
                      Python Flask App
                               |
                      MySQL Database
```

GitHub Actions and Jenkins operate as separate automation workflows. Jenkins performs its own testing before deploying the application to AWS EC2.

## 5. CI/CD Pipeline Workflow

The Jenkins pipeline automates the following stages:

### Stage 1: Checkout Code

Retrieves the application source code from the GitHub repository.

### Stage 2: Check Python

Verifies the Python environment available on the Jenkins server.

### Stage 3: Install Dependencies

Installs the required Python packages using `requirements.txt`.

### Stage 4: Run Tests

Executes automated application tests using Pytest. Deployment proceeds only when the tests pass.

### Stage 5: Deploy to AWS EC2

- Establishes an authenticated SSH connection using Jenkins-managed credentials.
- Fetches the latest repository changes.
- Deploys the exact commit tested by Jenkins.
- Installs application dependencies.
- Restarts the Gunicorn application service using systemd.

### Stage 6: Verify Deployment

Sends an HTTP request to the deployed application and verifies that it returns HTTP status code 200.

Jenkins is configured with SCM polling to detect repository changes approximately every five minutes.

## 6. Project Structure

```text
python-devops-task-manager/
|
|-- app.py
|-- database.py
|-- requirements.txt
|-- Jenkinsfile
|-- .gitignore
|-- README.md
|
|-- templates/
|   |-- index.html
|
|-- tests/
|   |-- test_app.py
|
|-- .github/
    |-- workflows/
        |-- python-test.yml
```

Local environment files and virtual environments are excluded from version control.

## 7. Database Design

**Database Name:** `taskmanager`

**Table Name:** `tasks`

| Column | Data Type | Description |
|---|---|---|
| id | INT | Primary key, auto-increment |
| task_name | VARCHAR(255) | Task description |
| status | VARCHAR(20) | Task completion status |

### Database Setup

```sql
CREATE DATABASE taskmanager;

USE taskmanager;

CREATE TABLE tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    task_name VARCHAR(255) NOT NULL,
    status VARCHAR(20) DEFAULT 'Pending'
);
```

## 8. Local Installation and Setup

### Prerequisites

- Python
- Git
- MySQL Server
- VS Code

### Clone the Repository

```bash
git clone https://github.com/shrikantjawanar-tech/python-devops-task-manager.git

cd python-devops-task-manager
```

### Create a Virtual Environment

```powershell
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root directory.

```env
DB_HOST=localhost
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_NAME=taskmanager
```

Create the MySQL database and table using the SQL commands provided in the database design section.

Never commit the `.env` file or database credentials to GitHub.

### Run the Application

```bash
python app.py
```

Open the local application in your browser:

```text
http://localhost:5000
```

## 9. Automated Testing

The project uses Pytest to validate application functionality.

Run the tests locally using:

```bash
python -m pytest -v
```

The automated home-page test uses mocked database connections, allowing the test to run without requiring a live MySQL database.

GitHub Actions executes automated tests on configured push and pull request events.

Jenkins also executes tests before deployment.

## 10. AWS Cloud Deployment

The application is hosted on an AWS EC2 instance running Ubuntu Linux.

### Server Components

- AWS EC2 virtual machine
- Ubuntu Linux
- Python virtual environment
- MySQL Server
- Gunicorn
- Nginx
- Systemd application service

Nginx receives incoming HTTP requests and forwards them to Gunicorn, which serves the Flask application.

Gunicorn listens on the local interface, while MySQL provides persistent database storage.

The application service is managed using systemd to support automatic startup and service restarts.

### Service Verification

```bash
sudo systemctl status taskmanager
```

```bash
sudo systemctl status nginx
```

```bash
sudo systemctl status mysql
```

## 11. Security Practices

The project incorporates the following security practices:

- SSH key-based authentication.
- Jenkins credentials management.
- Database credentials stored in environment variables.
- Sensitive files excluded using `.gitignore`.
- Dedicated MySQL application user.
- Gunicorn bound to the local network interface.
- MySQL not exposed directly to the public internet.
- SSH host key checking during deployment.

This is a learning and demonstration project. Additional security hardening is required before production use.

## 12. Deployment Verification

A successful Jenkins deployment produces output similar to:

```text
1 passed

AWS deployment completed successfully.

HTTP Status: 200

Application is running successfully.

CI/CD Pipeline completed successfully!

Finished: SUCCESS
```

Application code changes have been successfully deployed from GitHub to AWS EC2 through Jenkins and verified through the live web interface.

## 13. Live Application

The application is hosted on AWS EC2.

Demo URL: http://13.204.252.29

**Note:** The application is available only while the EC2 instance is running. The public IP address may change when the instance is stopped and restarted.

## 14. Key DevOps Concepts Implemented

- Source code management
- Continuous integration
- Continuous deployment
- Pipeline as code
- Automated testing
- Cloud infrastructure management
- Linux server administration
- SSH-based deployment automation
- Credentials and secrets management
- Reverse proxy configuration
- Application service management
- HTTP health verification
- Persistent database storage

## 15. Project Outcomes

- Developed a functional task management web application using Flask and MySQL.
- Configured GitHub Actions for automated application testing.
- Built a multi-stage Jenkins CI/CD pipeline.
- Deployed the application to AWS EC2.
- Automated application updates through SSH-based deployment.
- Configured Nginx and Gunicorn for application hosting.
- Implemented automated deployment health verification.
- Reduced manual deployment activities through pipeline automation.

## 16. Future Enhancements

- Docker containerization
- Docker Compose for multi-service environments
- Terraform for Infrastructure as Code
- Ansible for configuration management
- Kubernetes orchestration
- Prometheus and Grafana monitoring
- HTTPS using SSL/TLS certificates
- Automated rollback mechanisms
- Database backup automation
- User authentication and authorization
- Zero-downtime deployment
- Expanded automated test coverage

## 17. Author

**Shrikant Jawanar**

Aspiring DevOps Engineer

GitHub: [shrikantjawanar-tech](https://github.com/shrikantjawanar-tech)

---

This project was developed as a hands-on DevOps learning initiative to demonstrate practical experience with CI/CD automation, cloud deployment, Linux administration and application infrastructure management.