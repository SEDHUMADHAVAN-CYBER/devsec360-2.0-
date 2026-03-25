# API Documentation (v1)

Base URL: `http://localhost:8000/api/v1`

## Health
- `GET /health`

## Interactions
- `GET /interactions`
- Query params:
  - `protein` (optional)
  - `interaction_type` (optional)
  - `source` (optional)
  - `page` (default: 1)
  - `page_size` (default: 20, max: 100)

Example:
```bash
curl "http://localhost:8000/api/v1/interactions?protein=ACE2&page=1&page_size=10"
```

## Docking Job
- `POST /dock`
- Form-data:
  - `ligand`: `.pdbqt` file (required)
- Validation:
  - Only `.pdbqt`
  - Max size configurable via `MAX_UPLOAD_SIZE_MB`

Example:
```bash
curl -X POST "http://localhost:8000/api/v1/dock" \
  -F "ligand=@ligand.pdbqt"
```

## Docking Results
- `GET /results/{id}`

Example:
```bash
curl "http://localhost:8000/api/v1/results/1"
```
