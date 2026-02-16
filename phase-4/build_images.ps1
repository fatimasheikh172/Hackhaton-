Write-Host "Building backend Docker image..."

Set-Location backend

# Create a temporary requirements.txt with only essential packages
"fastapi==0.128.0" | Out-File -FilePath "temp_requirements.txt" -Encoding utf8
"uvicorn==0.24.0" | Out-File -FilePath "temp_requirements.txt" -Append -Encoding utf8

# Create a minimal Dockerfile for testing
@"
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
"@ | Out-File -FilePath "Dockerfile.temp" -Encoding utf8

# Build the temporary backend image
docker build -f Dockerfile.temp -t todo-backend:latest .

# Clean up
Remove-Item "temp_requirements.txt"
Remove-Item "Dockerfile.temp"

Write-Host "Backend image built successfully!"

Set-Location ..

Write-Host "Building frontend Docker image..."

Set-Location frontend

# Create a minimal Dockerfile for testing
@"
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
"@ | Out-File -FilePath "Dockerfile.temp" -Encoding utf8

# Build the temporary frontend image
docker build -f Dockerfile.temp -t todo-frontend:latest .

# Clean up
Remove-Item "Dockerfile.temp"

Write-Host "Frontend image built successfully!"
Write-Host "Images are now available for deployment:"
Write-Host "- todo-backend:latest"
Write-Host "- todo-frontend:latest"