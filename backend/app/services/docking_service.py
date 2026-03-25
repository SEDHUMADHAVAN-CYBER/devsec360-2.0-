from pathlib import Path
import subprocess

from sqlalchemy.orm import Session

from app.models.entities import DockingJob, DockingResult
from app.utils.config import settings


def _parse_vina_output(log_path: Path, output_pose: str) -> list[DockingResult]:
    rows: list[DockingResult] = []
    with log_path.open("r", encoding="utf-8") as f:
        lines = f.readlines()

    parsing = False
    for line in lines:
        if line.strip().startswith("mode"):
            parsing = True
            continue
        if parsing:
            parts = line.split()
            if len(parts) >= 4 and parts[0].isdigit():
                rows.append(
                    DockingResult(
                        mode=int(parts[0]),
                        affinity_kcal_mol=float(parts[1]),
                        rmsd_lb=float(parts[2]),
                        rmsd_ub=float(parts[3]),
                        pose_file=output_pose,
                    )
                )
    return rows


def run_docking_job(db: Session, ligand_path: Path) -> DockingJob:
    output_dir = Path(settings.docking_output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    job = DockingJob(ligand_filename=ligand_path.name, status="running")
    db.add(job)
    db.commit()
    db.refresh(job)

    out_pose = output_dir / f"job_{job.id}_out.pdbqt"
    log_file = output_dir / f"job_{job.id}.log"

    cmd = [
        settings.vina_executable,
        "--receptor",
        settings.receptor_pdbqt_path,
        "--ligand",
        str(ligand_path),
        "--out",
        str(out_pose),
        "--log",
        str(log_file),
        "--center_x",
        "0",
        "--center_y",
        "0",
        "--center_z",
        "0",
        "--size_x",
        "30",
        "--size_y",
        "30",
        "--size_z",
        "30",
    ]

    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        parsed = _parse_vina_output(log_file, out_pose.name)
        for row in parsed:
            row.job_id = job.id
            db.add(row)
        job.status = "completed"
        db.commit()
    except subprocess.CalledProcessError as exc:
        job.status = "failed"
        db.commit()
        raise RuntimeError(exc.stderr or "Vina execution failed") from exc

    db.refresh(job)
    return job
