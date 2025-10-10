import json
import threading
import time
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db, SessionLocal
from app.models.training import TrainingJob
from app.schemas.training import TrainingCreate, TrainingRead

router = APIRouter()


def _simulate_training(job_id: int, db_factory):
    db = db_factory()
    try:
        job = db.get(TrainingJob, job_id)
        if not job:
            return
        job.status = "running"
        db.commit()
        for _ in range(5):
            time.sleep(1)
        job.status = "succeeded"
        db.commit()
    finally:
        db.close()


@router.post("/", response_model=TrainingRead)
def create_training(payload: TrainingCreate, db: Session = Depends(get_db)):
    job = TrainingJob(name=payload.name, status="pending", config=payload.config)
    db.add(job)
    db.commit()
    db.refresh(job)

    t = threading.Thread(target=_simulate_training, args=(job.id, SessionLocal))
    t.daemon = True
    t.start()

    return job


@router.get("/", response_model=List[TrainingRead])
def list_jobs(db: Session = Depends(get_db)):
    return db.query(TrainingJob).order_by(TrainingJob.created_at.desc()).all()


@router.get("/{job_id}", response_model=TrainingRead)
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = db.get(TrainingJob, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Not found")
    return job
