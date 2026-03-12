from fastapi import APIRouter

from app.api.routes import admin, auth, chatbot, documents, favorites, health, landlords, notifications, properties, tenants, users

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(tenants.router)
api_router.include_router(landlords.router)
api_router.include_router(properties.router)
api_router.include_router(favorites.router)
api_router.include_router(documents.router)
api_router.include_router(admin.router)
api_router.include_router(chatbot.router)
api_router.include_router(notifications.router)
