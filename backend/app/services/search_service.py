from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.models.entities import Interaction


def list_interactions(
    db: Session,
    protein: str | None,
    interaction_type: str | None,
    source: str | None,
    page: int,
    page_size: int,
):
    stmt = select(Interaction)

    if protein:
        pattern = f"%{protein}%"
        stmt = stmt.where((Interaction.virus_protein.ilike(pattern)) | (Interaction.host_protein.ilike(pattern)))
    if interaction_type:
        stmt = stmt.where(Interaction.interaction_type.ilike(f"%{interaction_type}%"))
    if source:
        stmt = stmt.where(Interaction.source.ilike(f"%{source}%"))

    total_stmt = select(func.count()).select_from(stmt.subquery())
    total = db.scalar(total_stmt) or 0

    stmt = stmt.order_by(Interaction.id.desc()).offset((page - 1) * page_size).limit(page_size)
    items = db.scalars(stmt).all()

    return items, total
