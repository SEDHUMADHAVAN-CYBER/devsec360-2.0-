CREATE TABLE IF NOT EXISTS interactions (
  id SERIAL PRIMARY KEY,
  virus_protein VARCHAR(120) NOT NULL,
  host_protein VARCHAR(120) NOT NULL,
  interaction_type VARCHAR(80) NOT NULL,
  source VARCHAR(255) NOT NULL,
  evidence_summary TEXT DEFAULT '',
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_interactions_virus_protein ON interactions(virus_protein);
CREATE INDEX IF NOT EXISTS idx_interactions_host_protein ON interactions(host_protein);
CREATE INDEX IF NOT EXISTS idx_interactions_interaction_type ON interactions(interaction_type);
CREATE INDEX IF NOT EXISTS idx_interactions_source ON interactions(source);

CREATE TABLE IF NOT EXISTS docking_jobs (
  id SERIAL PRIMARY KEY,
  ligand_filename VARCHAR(255) NOT NULL,
  receptor_name VARCHAR(120) NOT NULL DEFAULT 'SARS-CoV-2 Spike',
  status VARCHAR(30) NOT NULL DEFAULT 'queued',
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS docking_results (
  id SERIAL PRIMARY KEY,
  job_id INTEGER NOT NULL REFERENCES docking_jobs(id) ON DELETE CASCADE,
  mode INTEGER NOT NULL,
  affinity_kcal_mol DOUBLE PRECISION NOT NULL,
  rmsd_lb DOUBLE PRECISION NOT NULL,
  rmsd_ub DOUBLE PRECISION NOT NULL,
  pose_file VARCHAR(255) NOT NULL
);
