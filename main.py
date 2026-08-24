import os
from datetime import datetime, timezone
from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="Python K8s Microservice")

# Auto-instruments standard HTTP metrics and exposes them at /metrics
Instrumentator().instrument(app).expose(app)

@app.get("/")
def root():
    return {
        "status": "online",
        "service": "python-k8s-app",
        "hostname": os.getenv("HOSTNAME", "localhost"),
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }

@app.get("/healthz")
def health_check():
    return {"status": "healthy"}
