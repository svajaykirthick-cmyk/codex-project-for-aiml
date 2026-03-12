# API Service

FastAPI backend for House Rental Verification Platform.

## Run locally (without Docker)

1. Create virtual environment and install:
   - `pip install -e .`
2. Set env values in project root `.env`
3. Run migrations:
   - `alembic upgrade head`
4. Start server:
   - `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`

## Endpoint groups

- Auth: `/auth/otp/request`, `/auth/otp/verify`, `/auth/refresh`, `/auth/logout`
- User: `/me`
- Tenant: `/tenants/profile`
- Landlord: `/landlords/pan/verify`, `/landlords/verification/status`, `/landlords/properties`, `/landlords/applications`
- Properties: `/properties`, `/properties/{id}`, `/properties/{id}/publish`, `/properties/{id}/media/presign`
- Favorites: `/favorites`
- Documents: `/documents/upload-url`, `/documents/confirm`, `/documents/{id}`
- Admin: `/admin/users`, `/admin/properties`, `/admin/verification-logs`
- Chatbot: `/chatbot/query`
- Notifications webhook: `/webhooks/whatsapp/delivery`
- Health: `/healthz`, `/readyz`
