from sqlalchemy.orm import Session
from autodrift.db.models import Dataset, DriftRun


def get_or_create_dataset(
    db: Session,
    name: str,
    owner: str | None = None,
    domain: str | None = None,
) -> Dataset:
    dataset = db.query(Dataset).filter(Dataset.name == name).first()
    if dataset:
        return dataset

    dataset = Dataset(name=name, owner=owner, domain=domain)
    db.add(dataset)
    db.commit()
    db.refresh(dataset)
    return dataset


def save_drift_run(
    db: Session,
    dataset_id: int,
    run_ts,
    results,
):
    drift_run = DriftRun(
        dataset_id=dataset_id,
        run_ts=run_ts,
        results=results,
    )
    db.add(drift_run)
    db.commit()
    return drift_run