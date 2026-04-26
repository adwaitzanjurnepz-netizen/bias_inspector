# Stage 1: Build Frontend
FROM node:18 AS frontend-build
WORKDIR /app
# Allow fallback if package-lock is missing
COPY frontend/package*.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build

# Stage 2: Setup Python Backend
FROM python:3.11-slim
WORKDIR /app/backend
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy Backend Logic
COPY backend/ .

# Copy Frontend static assets into FastAPI static dir
COPY --from=frontend-build /app/dist ./static

# Cloud Run defaults HTTP traffic to 8080
ENV PORT=8080
EXPOSE 8080

# Start Uvicorn pointing to main.py -> app
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT}"]
