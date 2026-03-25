from datetime import datetime
from sqlalchemy import String, Integer, DateTime, Text, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.utils.database import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    virus_protein: Mapped[str] = mapped_column(String(120), index=True)
    host_protein: Mapped[str] = mapped_column(String(120), index=True)
    interaction_type: Mapped[str] = mapped_column(String(80), index=True)
    source: Mapped[str] = mapped_column(String(255), index=True)
    evidence_summary: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class DockingJob(Base):
    __tablename__ = "docking_jobs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    ligand_filename: Mapped[str] = mapped_column(String(255))
    receptor_name: Mapped[str] = mapped_column(String(120), default="SARS-CoV-2 Spike")
    status: Mapped[str] = mapped_column(String(30), default="queued", index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    results = relationship("DockingResult", back_populates="job", cascade="all, delete-orphan")


class DockingResult(Base):
    __tablename__ = "docking_results"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    job_id: Mapped[int] = mapped_column(Integer, ForeignKey("docking_jobs.id"), index=True)
    mode: Mapped[int] = mapped_column(Integer)
    affinity_kcal_mol: Mapped[float] = mapped_column(Float)
    rmsd_lb: Mapped[float] = mapped_column(Float)
    rmsd_ub: Mapped[float] = mapped_column(Float)
    pose_file: Mapped[str] = mapped_column(String(255))

    job = relationship("DockingJob", back_populates="results")
