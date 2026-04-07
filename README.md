# Containerized AI Service - Module 14

This project demonstrates how to deploy a scalable AI service locally using Docker, and optimizing performance/latency via caching.

## Features
- **FastAPI**: High-performance Python web framework to serve the model.
- **Docker**: Containerized deployment ensuring environment consistency.
- **Latency Optimization & Caching**: Demonstrates how caching recurrent requests saves processing time.

## Project Structure
- `app/main.py`: The FastAPI application holding the AI simulation and endpoints.
- `requirements.txt`: Python package dependencies.
- `Dockerfile`: Instructions for containerizing the application.

## 1. Build the Docker Image

To bundle this application into a deployable container image, navigate to this project's root directory and run:

```powershell
docker build -t ai-service .
```

## 2. Run the Containerized Service

Run the container locally and map port 8000:

```powershell
docker run -d --name my-ai-service -p 8000:8000 ai-service
```

The API will now be running at `http://localhost:8000/`.

## 3. Test and Observe Optimization

We have two endpoints. Both accept a JSON body: `{"text": "your input string here"}`.

### Standard Endpoint (Uncached)
This mimics a heavy AI computation, taking at least 1.5 seconds.
```powershell
Invoke-RestMethod -Method Post -Uri "http://localhost:8000/predict" `
  -Headers @{"Content-Type"="application/json"} `
  -Body '{"text": "This is a great product!"}'
```
You will notice the `processing_time` in the response is >1.5 seconds. Every request with this payload takes >1.5 seconds.

### Optimized Endpoint (Cached)
This endpoint uses Python's LRU cache to store previous prediction results.
```powershell
Invoke-RestMethod -Method Post -Uri "http://localhost:8000/predict_cached" `
  -Headers @{"Content-Type"="application/json"} `
  -Body '{"text": "This is an awesome test!"}'
```
- **First request**: Takes >1.5 seconds (processing the new data).
- **Subsequent identical requests**: Almost instant! The `processing_time` will be very close to `0.0`. This is the power of application-level caching for scaling AI services.

## Clean Up

Stop and remove the container when done:
```powershell
docker stop my-ai-service
docker rm my-ai-service
```
