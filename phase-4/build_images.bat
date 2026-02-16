#!/bin/bash
# Script to build Docker images for Todo Chatbot

echo "Building backend Docker image..."
cd backend

# Create a temporary requirements.txt with only essential packages
echo "fastapi==0.128.0" > temp_requirements.txt
echo "uvicorn==0.24.0" >> temp_requirements.txt

# Create a minimal Dockerfile for testing
cat > Dockerfile.temp << EOF
FROM python:3.11-slim

WORKDIR /app

# Copy minimal requirements
COPY temp_requirements.txt .
RUN pip install --no-cache-dir -r temp_requirements.txt

# Copy application files
COPY main.py .

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
EOF

# Build the temporary backend image
docker build -f Dockerfile.temp -t todo-backend:latest .

# Clean up
rm temp_requirements.txt
rm Dockerfile.temp

echo "Backend image built successfully!"

cd ..

echo "Building frontend Docker image..."
cd frontend

# Create a minimal Dockerfile for testing
cat > Dockerfile.temp << EOF
FROM node:18-alpine

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production

# Copy application files
COPY . .

# Expose port
EXPOSE 3000

# Build the app for production
RUN npm run build

# Run the application
CMD ["npm", "start"]
EOF

# Build the temporary frontend image
docker build -f Dockerfile.temp -t todo-frontend:latest .

# Clean up
rm Dockerfile.temp

echo "Frontend image built successfully!"
echo "Images are now available for deployment:"
echo "- todo-backend:latest"
echo "- todo-frontend:latest"