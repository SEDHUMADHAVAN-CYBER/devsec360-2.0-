# Host–Pathogen Interaction Database and Molecular Docking Platform

Production-ready full-stack scaffold for SARS-CoV-2 **host–pathogen interaction (HPI)** exploration and **molecular docking** workflows.

## Stack
- Frontend: Next.js + Tailwind + React Query
- Backend: FastAPI + SQLAlchemy
- Database: PostgreSQL
- Docking engine: AutoDock Vina (CLI integration)
- Visualization: 3D viewer placeholder for 3Dmol.js/NGL integration
- Deployment: Docker Compose (local), AWS/Vercel-ready architecture

## Project Structure
```
/backend
  /app
    /api
    /models
    /services
    /utils
  main.py
/frontend
  /components
  /pages
  /hooks
  /services
/database
  schema.sql
  sample_dataset.sql
/docker
  Dockerfile.backend
  Dockerfile.frontend
  docker-compose.yml
/docs
  api.md
  deployment.md
```

## Quick Start
1. Add receptor file: `backend/data/receptors/spike.pdbqt`
2. Start services:
   ```bash
   docker compose -f docker/docker-compose.yml up --build
   ```
3. Open:
   - Web app: `http://localhost:3000`
   - FastAPI docs: `http://localhost:8000/docs`

## Core APIs
- `GET /api/v1/interactions`
- `GET /api/v1/interactions?protein=ACE2`
- `POST /api/v1/dock`
- `GET /api/v1/results/{id}`

See `docs/api.md` for detailed request/response usage.

## Engineering Notes
- File upload validation (`.pdbqt`, size limits)
- Pagination + indexed interaction search
- API-level error handling and typed schemas
- Designed for future async queue + GPU worker scaling
