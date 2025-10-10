from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from typing import List
import mimetypes

from app.db.session import get_db
from app.models.dataset import Dataset
from app.schemas.dataset import DatasetCreate, DatasetRead
from app.services.storage import save_upload

router = APIRouter()


@router.post("/", response_model=DatasetRead)
def create_dataset(
    name: str = Form(...),
    description: str | None = Form(None),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    exists = db.query(Dataset).filter(Dataset.name == name).first()
    if exists:
        raise HTTPException(status_code=409, detail="Dataset name exists")

    path, size, sha256 = save_upload(file.file, file.filename)
    mime, _ = mimetypes.guess_type(str(path))
    ds = Dataset(
        name=name,
        description=description,
        file_path=str(path),
        file_size=size,
        mime_type=mime,
        checksum_sha256=sha256,
        version=1,
    )
    db.add(ds)
    db.commit()
    db.refresh(ds)
    return ds


@router.get("/", response_model=List[DatasetRead])
def list_datasets(db: Session = Depends(get_db)):
    return db.query(Dataset).order_by(Dataset.created_at.desc()).all()


@router.get("/{dataset_id}", response_model=DatasetRead)
def get_dataset(dataset_id: int, db: Session = Depends(get_db)):
    ds = db.get(Dataset, dataset_id)
    if not ds:
        raise HTTPException(status_code=404, detail="Not found")
    return ds
