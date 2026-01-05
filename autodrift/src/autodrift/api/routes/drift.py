from fastapi import APIRouter, HTTPException
from autodrift.api.schemas.requests import DriftRequest
from autodrift.core.runner import run_autodrift

router = APIRouter(prefix="/drift", tags=["Drift Detection"])


@router.post("/run")
def run_drift(request: DriftRequest):
    try:
        event = run_autodrift(
            reference_path=request.reference_path,
            current_path=request.current_path,
            config_path=request.config_path,
            dataset_name=request.dataset_name,
        )
        return event.model_dump()
    except FileNotFoundError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))