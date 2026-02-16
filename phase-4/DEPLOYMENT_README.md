# Todo Chatbot Kubernetes Deployment

## Current Status
The Kubernetes deployment infrastructure is partially complete:

✅ Kubernetes cluster is running (Docker Desktop Kubernetes)  
✅ Todo namespace has been created  
✅ Helm chart structure is complete with all necessary templates  
✅ Helm chart has been deployed (using placeholder images)  
✅ Services are configured (LoadBalancer for frontend, ClusterIP for backend)  

❌ Docker images for frontend and backend have not been built due to timeout issues  
❌ Actual application deployment is pending until images are built  

## Completed Components

### 1. Dockerfiles
- `frontend/Dockerfile` - For the React frontend application
- `backend/Dockerfile` - For the Python FastAPI backend application

### 2. Helm Chart
Located at `charts/todo-chatbot/`:
- `Chart.yaml` - Chart metadata
- `values.yaml` - Configuration values
- `templates/_helpers.tpl` - Template helper functions
- `templates/frontend-deployment.yaml` - Frontend deployment
- `templates/frontend-service.yaml` - Frontend service
- `templates/backend-deployment.yaml` - Backend deployment
- `templates/backend-service.yaml` - Backend service

## Next Steps to Complete Deployment

### Step 1: Build Docker Images
Run these commands to build the Docker images:

```bash
# Build backend image
cd backend
docker build -t todo-backend:latest .
cd ..

# Build frontend image
cd frontend
docker build -t todo-frontend:latest .
cd ..
```

### Step 2: Verify Images
Check that the images were built successfully:

```bash
docker images | grep todo-
```

### Step 3: Redeploy with Correct Images
Once images are built, the deployment should automatically use them since they're tagged as "latest" and the pull policy is "IfNotPresent". If needed, restart the deployments:

```bash
kubectl rollout restart deployment/todo-app-todo-chatbot-backend -n todo
kubectl rollout restart deployment/todo-app-todo-chatbot-frontend -n todo
```

### Step 4: Verify Deployment
Check that all pods are running:

```bash
kubectl get pods -n todo
```

### Step 5: Access the Application
Get the frontend service URL:

```bash
minikube service todo-app-todo-chatbot-frontend -n todo --url
```

Or if using Docker Desktop Kubernetes:

```bash
kubectl get service todo-app-todo-chatbot-frontend -n todo
```

The service should be accessible at the EXTERNAL-IP on port 3000.

## Troubleshooting

If pods remain in "ImagePullBackOff" status, ensure the images are built and tagged correctly.

If pods remain in "ContainerCreating" status, check the events:
```bash
kubectl describe pod <pod-name> -n todo
```

## Architecture

- Frontend: React application served via Node.js/Next.js
- Backend: Python FastAPI application
- Communication: Frontend communicates with backend via REST API
- Networking: Service-to-service communication within the cluster
- Scaling: Both services configured with 2 replicas for high availability