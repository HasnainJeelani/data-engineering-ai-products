from fastapi import FastAPI
from autodrift.api.routes.drift import router as drift_router

app = FastAPI(
    title="AutoDrift",
    description="Automated Data Drift Detection Platform",
    version="0.1.0",
)

app.include_router(drift_router)


@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/")
def root():
    return {
        "service": "AutoDrift",
        "status": "running",
        "docs": "/docs"
    }