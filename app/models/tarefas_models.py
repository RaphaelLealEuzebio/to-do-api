from app.core.database_core import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Integer, String
from app.schemas.tarefas_schemas import Status_Task

class TarefaModel(Base):
    __tablename__ = 'Tarefa'

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    descricao: Mapped[str]
    criado_em: Mapped[str]
    status: Mapped[Status_Task]