Great — here is a **clean, complete, start-to-end explanation** of how to:

✅ Write a Flask API
✅ Dockerize it
✅ Deploy it to **Docker Desktop Kubernetes**
✅ Fix the image-pull issue using `imagePullPolicy: Never`
✅ Use all correct commands in the right order

This is a **ready-to-follow guide** you can copy & keep.

---

# ⭐ FINAL WORKING SETUP (Flask → Docker → Kubernetes Desktop)

---

# 1️⃣ Create the Project

```
flask-hello-k8s/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── k8s/
    ├── deployment.yaml   ← modified version below
    └── service.yaml
```

---

# 2️⃣ Flask API (app.py)

```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def hello():
    return jsonify(message="Hello, world from Flask on Kubernetes!")

@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

---

# 3️⃣ Requirements (requirements.txt)

```
Flask==2.3.4
gunicorn==21.2.0
```

---

# 4️⃣ Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app", "--workers", "2", "--threads", "2"]
```

---

# 5️⃣ IMPORTANT: Build the Docker Image

(used by Docker Desktop Kubernetes)

```bash
docker build -t flask-hello:latest .
```

Verify:

```bash
docker images | grep flask-hello
```

You should see it.

---

# 6️⃣ Kubernetes Deployment (deployment.yaml)

### ⭐ With the required fix: `imagePullPolicy: Never`

Inside `k8s/deployment.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: flask-hello-deployment
  labels:
    app: flask-hello
spec:
  replicas: 2
  selector:
    matchLabels:
      app: flask-hello
  template:
    metadata:
      labels:
        app: flask-hello
    spec:
      containers:
        - name: flask-hello
          image: flask-hello:latest     # local image tag
          imagePullPolicy: Never        # <— IMPORTANT for Docker Desktop
          ports:
            - containerPort: 5000
          readinessProbe:
            httpGet:
              path: /health
              port: 5000
            initialDelaySeconds: 3
            periodSeconds: 5
          livenessProbe:
            httpGet:
              path: /health
              port: 5000
            initialDelaySeconds: 10
            periodSeconds: 10
```

---

# 7️⃣ Kubernetes Service (service.yaml)

```yaml
apiVersion: v1
kind: Service
metadata:
  name: flask-hello-service
spec:
  type: NodePort
  selector:
    app: flask-hello
  ports:
    - port: 5000
      targetPort: 5000
      nodePort: 30007
```

---

# 8️⃣ Deploy to Docker Desktop Kubernetes

Run these in order:

### **Apply the Deployment**

```bash
kubectl apply -f k8s/deployment.yaml
```

### **Apply the Service**

```bash
kubectl apply -f k8s/service.yaml
```

---

# 9️⃣ Verify Kubernetes Deployment

### List pods:

```bash
kubectl get pods
```

Expected:

```
NAME                                      READY   STATUS    AGE
flask-hello-deployment-xxxxx              1/1     Running   10s
```

If pods are still not running, restart them:

```bash
kubectl delete pod -l app=flask-hello
```

They will restart and should now work.

---

# 🔟 Access the API

Because we used **NodePort: 30007**, open:

```
http://localhost:30007/
```

Health check endpoint:

```
http://localhost:30007/health
```

---

# 1️⃣1️⃣ Useful Debugging Commands

### Get service info:

```bash
kubectl get svc flask-hello-service
```

### Get logs:

```bash
kubectl logs <pod-name>
```

### Describe a pod (shows image errors):

```bash
kubectl describe pod <pod-name>
```

### Port-forward (alternative access):

```bash
kubectl port-forward svc/flask-hello-service 5000:5000
```

Then visit:

```
http://localhost:5000/
```

---

# 🎉 You now have:

✔ Flask API
✔ Docker container
✔ Kubernetes deployment on desktop
✔ Working NodePort service
✔ Fixed image pull issues

---


