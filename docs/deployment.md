# Deployment Guide

## Local Docker Deployment
1. Ensure Docker + Docker Compose are installed.
2. Place Spike receptor file at `backend/data/receptors/spike.pdbqt`.
3. Run:
   ```bash
   docker compose -f docker/docker-compose.yml up --build
   ```
4. Access:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000/docs

## AWS Production Blueprint
- **Frontend**: Deploy Next.js on Vercel or AWS Amplify.
- **Backend**: Deploy FastAPI container on ECS Fargate behind ALB.
- **Database**: RDS PostgreSQL with Multi-AZ.
- **Storage**: S3 for uploaded ligands and docking artifacts.
- **Queue (recommended for scale)**: SQS + worker service for async docking jobs.
- **Security**:
  - IAM least privilege
  - Secrets Manager for DB/API secrets
  - WAF + TLS termination at ALB/CloudFront
  - Audit logging in CloudWatch

## ISO/FAIR Alignment Notes
- ISO 9001: versioned APIs, CI checks, documented procedures.
- ISO 27001: access control, data encryption, security monitoring.
- FAIR: metadata fields (`source`, evidence summary), machine-readable API, provenance.
