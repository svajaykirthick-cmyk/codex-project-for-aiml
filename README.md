# House Rental Verification Platform

Monorepo with:
- Next.js frontend (`apps/web`)
- FastAPI backend (`apps/api`)
- Shared TypeScript API types (`packages/shared`)

## Local development

1. Copy env:
   - `cp .env.example .env`
2. Start stack:
   - `docker compose up --build`
3. Open:
   - Web: `http://localhost:3000`
   - API docs: `http://localhost:8000/docs`

## Security controls included

- OTP-based phone authentication
- JWT access + refresh sessions
- RBAC for Tenant, Landlord, Admin
- API rate limiting (global and auth)
- Secure upload validation and presigned uploads
- AES-256 envelope encryption metadata for sensitive documents
- Audit + verification logs
- Scheduled deletion for documents after 30 days

## Deployment (AWS-first)

See `infra/aws/README.md` for ECS/Fargate, RDS, S3-compatible object storage, and TLS guidance.
