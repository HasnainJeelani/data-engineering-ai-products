from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey
from datetime import datetime

from autodrift.db.base import Base


class Dataset(Base):
    __tablename__ = "datasets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    owner = Column(String, nullable=True)
    domain = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class DriftRun(Base):
    __tablename__ = "drift_runs"

    id = Column(Integer, primary_key=True, index=True)
    dataset_id = Column(
        Integer,
        ForeignKey("datasets.id"),
        nullable=False,
        index=True,
    )
    run_ts = Column(DateTime, nullable=False)
    results = Column(JSON, nullable=False)