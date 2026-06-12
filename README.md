🐦 Flappy Bird DevSecOps on AWS

A production-ready Flappy Bird game built using Flask, PostgreSQL, Docker, Nginx, and AWS Cloud services.

This project demonstrates modern Cloud Engineering, DevOps, and DevSecOps practices including containerization, CI/CD, security scanning, monitoring, and scalable AWS infrastructure.

---

Architecture

Users
   │
   ▼
Route53
   │
   ▼
Application Load Balancer
   │
   ▼
Auto Scaling Group
   │
   ▼
EC2 Instances
   │
   ▼
Nginx
   │
   ▼
Gunicorn
   │
   ▼
Flask Application
   │
   ▼
Amazon RDS PostgreSQL
   │
   ▼
CloudWatch
   │
   ▼
SNS Notifications

---

Technology Stack

Frontend

- HTML5
- CSS3
- JavaScript
- Canvas API

Backend

- Python
- Flask
- SQLAlchemy
- Flask-Migrate

Database

- PostgreSQL
- Amazon RDS

Containerization

- Docker
- Docker Compose

Reverse Proxy

- Nginx

Cloud

- AWS EC2
- AWS RDS
- AWS ALB
- AWS Auto Scaling
- AWS Route53
- AWS CloudWatch
- AWS SNS

DevSecOps

- GitHub Actions
- Bandit
- Gitleaks
- Trivy

---

Features

- User Registration
- Session Tracking
- Score Persistence
- Global Leaderboard
- Health Monitoring
- Dockerized Deployment
- Cloud Ready Architecture
- Security Scanning Pipeline

---

Project Structure

flappybird-devsecops/

├── app.py
├── config.py
├── models.py
├── routes.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── gunicorn.conf.py
│
├── database/
│   └── init.sql
│
├── nginx/
│   └── nginx.conf
│
├── templates/
│   ├── index.html
│   └── leaderboard.html
│
├── static/
│   ├── css/
│   └── js/
│
└── .github/
    └── workflows/

---

Local Setup

Clone repository:

git clone <repository-url>

cd flappybird-devsecops

Create environment:

python3 -m venv venv

source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Start application:

python app.py

Open:

http://localhost:5000

---

Docker Setup

Build:

docker compose build

Run:

docker compose up -d

Check:

docker ps

Open:

http://localhost

---

Database

Tables:

- users
- scores
- game_sessions

Database engine:

PostgreSQL

---

Health Check

Endpoint:

/api/health

Used by:

- Nginx
- Application Load Balancer
- Auto Scaling
- CloudWatch

---

Security

Security controls implemented:

- Non-root Docker user
- Environment variables for secrets
- Security groups
- HTTPS ready architecture
- Database isolation
- Dependency scanning

Tools:

- Bandit
- Gitleaks
- Trivy

---

Monitoring

CloudWatch Metrics:

- CPU Utilization
- Memory Usage
- Disk Usage
- Application Logs

Alerts:

- Instance Failure
- High CPU
- High Memory
- Database Connectivity Failure

Notifications:

- Amazon SNS

---

CI/CD Pipeline

Developer Push
      │
      ▼
GitHub Actions
      │
      ▼
Bandit
      │
      ▼
Gitleaks
      │
      ▼
Trivy
      │
      ▼
Docker Build
      │
      ▼
Docker Hub
      │
      ▼
AWS Deployment

---

Future Enhancements

- User Authentication
- JWT Tokens
- Multiplayer Mode
- Redis Caching
- Terraform Infrastructure
- Kubernetes Deployment
- Blue/Green Deployment
- AWS ECS
- AWS EKS

---

Author

Naveen Kumar

Cloud | DevOps | Networking | AWS | Python