from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.services.docking_service import _parse_vina_output


def test_parse_vina_output(tmp_path: Path):
    log = tmp_path / "job.log"
    log.write_text(
        """
-----+------------+----------+----------
mode |   affinity | dist from best mode
     | (kcal/mol) | rmsd l.b.| rmsd u.b.
-----+------------+----------+----------
   1       -7.3      0.000      0.000
   2       -6.9      2.120      3.411
""",
        encoding="utf-8",
    )

    parsed = _parse_vina_output(log, "out.pdbqt")
    assert len(parsed) == 2
    assert parsed[0].affinity_kcal_mol == -7.3
