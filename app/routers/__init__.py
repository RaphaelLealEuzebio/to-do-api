from fastapi import APIRouter
from app.controllers.usuario_controller import router as usuario_router

api_router = APIRouter()

api_router.include_router(usuario_router)