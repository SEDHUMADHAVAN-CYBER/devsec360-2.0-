from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import DockingJob, DockingResult
from app.models.schemas import DockingJobDetail, InteractionPage
from app.services.docking_service import run_docking_job
from app.services.search_service import list_interactions
from app.utils.config import settings
from app.utils.database import get_db

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "ok"}


@router.get("/interactions", response_model=InteractionPage)
def get_interactions(
    protein: str | None = Query(default=None),
    interaction_type: str | None = Query(default=None),
    source: str | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    items, total = list_interactions(db, protein, interaction_type, source, page, page_size)
    return InteractionPage(items=items, total=total, page=page, page_size=page_size)


@router.post("/dock", response_model=dict)
async def dock_ligand(ligand: UploadFile = File(...), db: Session = Depends(get_db)):
    if not ligand.filename.endswith(".pdbqt"):
        raise HTTPException(status_code=400, detail="Only .pdbqt ligand files are supported.")

    contents = await ligand.read()
    size_mb = len(contents) / (1024 * 1024)
    if size_mb > settings.max_upload_size_mb:
        raise HTTPException(status_code=413, detail=f"File too large. Limit is {settings.max_upload_size_mb} MB.")

    upload_dir = Path(settings.upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)

    target = upload_dir / ligand.filename
    target.write_bytes(contents)

    try:
        job = run_docking_job(db, target)
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    return {"job_id": job.id, "status": job.status}


@router.get("/results/{job_id}", response_model=DockingJobDetail)
def get_results(job_id: int, db: Session = Depends(get_db)):
    job = db.scalar(select(DockingJob).where(DockingJob.id == job_id))
    if not job:
        raise HTTPException(status_code=404, detail="Docking job not found.")

    results = db.scalars(
        select(DockingResult).where(DockingResult.job_id == job.id).order_by(DockingResult.mode.asc())
    ).all()
    return DockingJobDetail(job=job, results=results)
