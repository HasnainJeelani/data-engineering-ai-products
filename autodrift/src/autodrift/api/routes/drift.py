from fastapi import APIRouter, HTTPException
from autodrift.api.schemas.requests import DriftRequest
from autodrift.core.runner import run_autodrift
from autodrift.db.session import SessionLocal
from autodrift.db.repository import get_or_create_dataset, save_drift_run

router = APIRouter(prefix="/drift", tags=["Drift Detection"])


@router.post("/run")
def run_drift(request: DriftRequest):
    db = SessionLocal()
    try:
        event = run_autodrift(
            reference_path=request.reference_path,
            current_path=request.current_path,
            config_path=request.config_path,
            dataset_name=request.dataset_name,
        )

        dataset = get_or_create_dataset(db, name=event.dataset)

        save_drift_run(
            db=db,
            dataset_id=dataset.id,
            run_ts=event.run_ts,
            results=[r.model_dump() for r in event.results],
        )

        return event.model_dump()

    except FileNotFoundError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()