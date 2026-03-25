from datetime import datetime
from pydantic import BaseModel, Field


class InteractionOut(BaseModel):
    id: int
    virus_protein: str
    host_protein: str
    interaction_type: str
    source: str
    evidence_summary: str
    created_at: datetime

    class Config:
        from_attributes = True


class InteractionPage(BaseModel):
    items: list[InteractionOut]
    total: int
    page: int
    page_size: int


class DockingJobOut(BaseModel):
    id: int
    status: str
    ligand_filename: str
    receptor_name: str
    created_at: datetime

    class Config:
        from_attributes = True


class DockingResultOut(BaseModel):
    mode: int
    affinity_kcal_mol: float = Field(description="Binding affinity in kcal/mol")
    rmsd_lb: float
    rmsd_ub: float
    pose_file: str

    class Config:
        from_attributes = True


class DockingJobDetail(BaseModel):
    job: DockingJobOut
    results: list[DockingResultOut]
