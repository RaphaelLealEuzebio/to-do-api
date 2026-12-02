from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database_core import get_db
from app.repository.usuario_repository import UsuarioRepository
from app.service.usuario_service import UsuarioService
from app.schemas.usuario_schema import UsuarioRequest, UsuarioResponse

router = APIRouter(prefix="/Usuarios", tags=["Usuarios"])

def get_usuario_repository(db: Session = Depends(get_db)) -> UsuarioRepository:
    return UsuarioRepository(db)
    
def get_usuario_service(repo: UsuarioRepository = Depends(get_usuario_repository))-> UsuarioService:
    return UsuarioService(repo)

@router.get("/listar_usuarios", response_model=list[UsuarioResponse])
def listar_usuario(service: UsuarioService = Depends(get_usuario_service)):
    return service.usuarios()

