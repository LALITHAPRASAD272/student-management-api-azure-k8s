🚀 Student Management System (Flask + Docker + Kubernetes + Azure)

📌 Project Overview
This project is a cloud-based **Student Management System API** built using **Python Flask** and deployed using **Docker and Kubernetes (AKS)**.

It performs basic CRUD operations and is connected to **Azure Database for MySQL**.

---

🏗️ Architecture

User → LoadBalancer → Kubernetes Pods → Flask App → Azure MySQL

---

🛠️ Tech Stack

- Python (Flask)
- Docker
- Kubernetes (AKS)
- Azure MySQL
- Azure VM
- Gunicorn

---

⚙️ Features

- Add student
- View all students
- Get student by ID
- Delete student

---

🐳 Docker

Build Image
```bash
docker build -t student-app .
Push to Docker Hub
docker tag student-app <dockerhub-username>/student-app:latest
docker push <dockerhub-username>/student-app:latest

☸️ Kubernetes Deployment
Apply Deployment
kubectl apply -f deployment.yaml
Apply Service
kubectl apply -f service.yaml
Get External IP
kubectl get svc

🌐 API Endpoints
Method	Endpoint	Description
GET	/	Health check
GET	/students	Get all students
POST	/students	Add student
GET	/students/id	Get by ID
DELETE	/students/id	Delete student

🧪 Sample Request
curl -X POST http://<EXTERNAL-IP>/students \
-H "Content-Type: application/json" \
-d '{"name":"Prasad","email":"prasad@gmail.com","course":"Python"}'

⚠️ Challenges & Fixes

❌ MySQL Connection Timeout

✔ Fixed by updating Azure firewall rules

❌ SSL Error

✔ Added SSL config in connection string

❌ 500 Internal Server Error

✔ Debugged using kubectl logs

❌ Table Not Found

✔ Used db.create_all()

📚 Learnings
Docker containerization
Kubernetes deployment & services
Azure cloud networking
Debugging real-world issues
