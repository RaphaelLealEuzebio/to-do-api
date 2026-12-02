from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database_core import get_db
from app.repository.tarefas_repository import TarefaRepository
from app.service.tarefas_service import TarefasService
from app.schemas.tarefas_schemas import TarefaRequest,TarefaResponse

router = APIRouter(prefix="/Tarefas", tags=["Tarefas"])

def get_tarefa_repository(db:Session = Depends(get_db))-> TarefaRepository:
    return TarefaRepository(db)

def get_tarefa_service(repo: TarefaRepository = Depends(get_tarefa_repository)) -> TarefasService:
    return TarefasService(repo)

@router.get("/listar_tarefas", response_model=list[TarefaResponse])
def listar_todas_as_tarefas(service: TarefasService = Depends(get_tarefa_service)):
    return [] #return service.listar_todas_tarefas()