# AWS Deployment Skeleton

## Recommended architecture
- Frontend: Next.js on ECS/Fargate behind ALB or on Vercel with API origin allowlist.
- API: FastAPI on ECS/Fargate behind ALB (HTTPS only).
- Database: Amazon RDS PostgreSQL.
- Cache/queue: ElastiCache Redis.
- Object storage: Amazon S3.
- Secrets: AWS Secrets Manager / SSM Parameter Store.
- Keys: AWS KMS for master encryption key.
- CDN: CloudFront for static assets.

## Production requirements
- Enforce TLS 1.2+
- Restrict security groups and VPC private subnets for DB/Redis
- Rotate JWT and integration keys regularly
- Enable access logs and audit retention
- Configure lifecycle policy for temporary objects/documents
