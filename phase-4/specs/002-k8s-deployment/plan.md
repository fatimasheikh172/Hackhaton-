# Implementation Plan: Phase IV - Local Kubernetes Deployment

## Technical Context

- **Target Platform**: Local Minikube cluster (4 CPUs, 8GB memory)
- **Containerization**: Gordon (docker ai) exclusively for Dockerfile generation and image building
- **Orchestration**: Kubernetes via Minikube
- **Packaging**: Helm charts for deployment
- **Application**: Phase III Todo Chatbot (frontend + backend components)
- **Frontend**: React application (assumed in ./frontend directory)
- **Backend**: Node.js application (assumed in ./backend directory)
- **Namespace**: "todo" for all resources
- **Tools**: Gordon, kubectl-ai, kagent only (no manual file creation)

## Constitution Check

Based on `.specify/memory/constitution.md`, this plan aligns with:
- **Principle 7: Cloud-Native First** - Using Kubernetes for deployment
- **Principle 8: Infrastructure Automation** - Using kubectl-ai and kagent for operations
- **Technical Standards** - Following cloud-native practices with automated infrastructure

## Phase 0: Preparation & Cluster Startup

**Goal**: Set up the Minikube cluster with required resources and verify connectivity.

**Commands**:
1. Start Minikube with adequate resources:
   ```
   minikube start --cpus 4 --memory 8192 --driver=docker
   ```

2. Verify cluster is running:
   ```
   kubectl cluster-info
   ```

3. Create "todo" namespace:
   ```
   kubectl create namespace todo
   ```

4. Verify namespace creation:
   ```
   kubectl get namespaces
   ```

**Success indicators**:
- Minikube cluster status shows "Running" with 4 CPUs and ~8GB memory
- `kubectl cluster-info` displays cluster endpoints without errors
- "todo" namespace appears in namespace list

**Next phase gate**: All commands return success and cluster is verified operational.

## Phase 1: Containerize Frontend with Gordon

**Goal**: Use Gordon to containerize the frontend React application for Kubernetes deployment.

**Commands**:
1. Navigate to frontend directory:
   ```
   cd frontend
   ```

2. Use Gordon to containerize the React app:
   ```
   docker ai "containerize this React app for Kubernetes production best practices"
   ```

3. Build the Docker image:
   ```
   docker ai "build and tag the image as todo-frontend:latest"
   ```

4. Verify image exists:
   ```
   docker images | grep todo-frontend
   ```

5. Return to project root:
   ```
   cd ..
   ```

**Success indicators**:
- Gordon generates appropriate Dockerfile for React app
- Docker image "todo-frontend:latest" is created successfully
- No build errors occur

**Next phase gate**: Docker image for frontend is successfully built and available locally.

## Phase 2: Containerize Backend with Gordon

**Goal**: Use Gordon to containerize the backend application for Kubernetes deployment.

**Commands**:
1. Navigate to backend directory:
   ```
   cd backend
   ```

2. Use Gordon to containerize the backend app:
   ```
   docker ai "containerize this Node.js backend app for Kubernetes production best practices"
   ```

3. Build the Docker image:
   ```
   docker ai "build and tag the image as todo-backend:latest"
   ```

4. Verify image exists:
   ```
   docker images | grep todo-backend
   ```

5. Return to project root:
   ```
   cd ..
   ```

**Success indicators**:
- Gordon generates appropriate Dockerfile for Node.js backend
- Docker image "todo-backend:latest" is created successfully
- No build errors occur

**Next phase gate**: Docker image for backend is successfully built and available locally.

## Phase 3: Generate Helm Chart(s) using kubectl-ai / kagent

**Goal**: Create a Helm chart for the Todo Chatbot application using AI tools.

**Commands**:
1. Generate Helm chart for the application:
   ```
   kubectl-ai "create a Helm chart for a React frontend todo app with 2 replicas, service type LoadBalancer, namespace todo"
   ```

2. If the above doesn't include backend, generate backend chart as well:
   ```
   kubectl-ai "create Helm templates for Node.js backend todo service with 2 replicas, ClusterIP service, namespace todo"
   ```

3. Alternatively, if kubectl-ai doesn't create chart structure, use kagent:
   ```
   kagent "generate Helm chart for todo chatbot application with frontend and backend services"
   ```

4. Inspect generated chart:
   ```
   ls -la charts/todo-chatbot/
   ```

**Success indicators**:
- Helm chart directory is created with templates for frontend and backend
- Templates include Deployment, Service, and namespace configurations
- Values file contains configurable parameters for both services

**Next phase gate**: Valid Helm chart structure exists with templates for both frontend and backend.

## Phase 4: Deploy via Helm + kubectl-ai

**Goal**: Deploy the Todo Chatbot application using Helm charts to the Minikube cluster.

**Commands**:
1. Install the Helm chart to the todo namespace:
   ```
   helm install todo-app charts/todo-chatbot --namespace todo --set frontend.image=todo-frontend:latest --set backend.image=todo-backend:latest
   ```

2. Check deployment status:
   ```
   kubectl get pods -n todo
   ```

3. Check services:
   ```
   kubectl get services -n todo
   ```

4. Monitor deployment rollout:
   ```
   kubectl rollout status deployment/todo-frontend -n todo
   kubectl rollout status deployment/todo-backend -n todo
   ```

5. If services aren't exposed properly, use kubectl-ai to fix:
   ```
   kubectl-ai "make sure frontend service is exposed externally in todo namespace"
   ```

**Success indicators**:
- All pods show "Running" status
- Services are created with appropriate types (LoadBalancer for frontend, ClusterIP for backend)
- Deployment rollout completes successfully for both frontend and backend

**Next phase gate**: All pods are running and services are created as expected.

## Phase 5: Verify & Troubleshoot (using kubectl-ai "check why..." / kagent "analyze...")

**Goal**: Validate the deployment and troubleshoot any issues using AI-powered tools.

**Commands**:
1. Check if all pods are healthy:
   ```
   kubectl get pods -n todo -o wide
   ```

2. Use kubectl-ai to diagnose potential issues:
   ```
   kubectl-ai "check why pods are failing in todo namespace"
   ```

3. Check service accessibility:
   ```
   kubectl get svc -n todo
   ```

4. Get Minikube service URL for frontend:
   ```
   minikube service todo-frontend -n todo --url
   ```

5. Analyze application with kagent:
   ```
   kagent "analyze the todo-app release in todo namespace for any issues"
   ```

6. Check logs for both services:
   ```
   kubectl logs -l app=todo-frontend -n todo
   kubectl logs -l app=todo-backend -n todo
   ```

7. Test inter-service communication:
   ```
   kubectl exec -it -l app=todo-frontend -n todo -- wget -qO- http://todo-backend-service:3000/health
   ```

**Success indicators**:
- No CrashLoopBackOff or other failure states in pods
- Frontend service is accessible via Minikube tunnel/URL
- Backend API is reachable from within the cluster
- Logs show successful startup for both services

**Next phase gate**: All services are running, accessible, and communicating properly.

## Phase 6: Advanced Validation & Optimization (kagent "optimize resource allocation", "cluster health")

**Goal**: Optimize resource allocation and validate overall cluster health.

**Commands**:
1. Run comprehensive cluster analysis with kagent:
   ```
   kagent "analyze cluster health and resource allocation for todo namespace"
   ```

2. Optimize resource allocation:
   ```
   kagent "optimize resource allocation for todo-app deployments"
   ```

3. Run security scan with kubectl-ai:
   ```
   kubectl-ai "run security scan on todo-app deployments in todo namespace"
   ```

4. Check resource usage:
   ```
   kubectl top pods -n todo
   ```

5. Validate that all Phase III functionality is preserved:
   ```
   # Test basic connectivity and features
   curl $(minikube service todo-frontend -n todo --url)/api/health
   ```

6. Run performance validation:
   ```
   kubectl-ai "check performance of todo-app in todo namespace"
   ```

**Success indicators**:
- kagent reports cluster health as optimal
- Resource allocation is optimized
- All original Phase III functionality is preserved
- No security vulnerabilities detected

**Next phase gate**: Cluster is healthy, resources are optimized, and application functionality is validated.

## Phase 7: Final Demo / Teardown

**Goal**: Demonstrate the completed deployment and provide teardown instructions.

**Commands**:
1. Final verification of application functionality:
   ```
   echo "Frontend URL: $(minikube service todo-frontend -n todo --url)"
   echo "Backend URL: $(minikube service todo-backend -n todo --url)"
   ```

2. Run end-to-end test:
   ```
   # Visit the frontend URL to interact with the Todo Chatbot
   # Verify all features work as in Phase III
   ```

3. Document final state for demo:
   ```
   kubectl get all -n todo
   ```

4. For cleanup when finished:
   ```
   helm uninstall todo-app -n todo
   kubectl delete namespace todo
   minikube stop
   ```

**Success indicators**:
- Application is fully functional via the provided URLs
- All original Todo Chatbot features are working
- Helm release "todo-app" shows as healthy
- kagent reports healthy cluster state

**Completion**: Phase IV deployment is complete with the Todo Chatbot running on Kubernetes.

## Gate Evaluation

- All constitution principles are followed (cloud-native, automation)
- Only approved tools (Gordon, kubectl-ai, kagent) are used
- Manual file creation is avoided
- Resource requirements (4 CPUs, 8GB RAM) are met
- Deployment follows cloud-native best practices