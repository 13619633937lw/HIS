from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List
import os

from app.db.session import get_db
from app.models.model_registry import ModelArtifact
from app.schemas.model_registry import ModelCreate, ModelRead
from app.services.storage import save_upload

router = APIRouter()


@router.post("/", response_model=ModelRead)
def create_model(
    name: str = Form(...),
    version: str = Form(...),
    framework: str | None = Form(None),
    description: str | None = Form(None),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    exists = (
        db.query(ModelArtifact)
        .filter(ModelArtifact.name == name, ModelArtifact.version == version)
        .first()
    )
    if exists:
        raise HTTPException(status_code=409, detail="Model version exists")

    path, size, sha256 = save_upload(file.file, file.filename)

    ma = ModelArtifact(
        name=name,
        version=version,
        framework=framework,
        description=description,
        uri=str(path),
    )
    db.add(ma)
    db.commit()
    db.refresh(ma)
    return ma


@router.get("/", response_model=List[ModelRead])
def list_models(db: Session = Depends(get_db)):
    return db.query(ModelArtifact).order_by(ModelArtifact.created_at.desc()).all()


@router.get("/{model_id}", response_model=ModelRead)
def get_model(model_id: int, db: Session = Depends(get_db)):
    ma = db.get(ModelArtifact, model_id)
    if not ma:
        raise HTTPException(status_code=404, detail="Not found")
    return ma
