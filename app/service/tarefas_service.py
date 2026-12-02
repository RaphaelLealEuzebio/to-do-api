from app.repository.tarefas_repository import TarefaRepository

class TarefasService:
    def __init__(self, tarefa_repository: TarefaRepository):
        self.tarefa_repository = tarefa_repository
        
    def buscar_tarefa(self, nome:str):
        tarefa = self.tarefa_repository.buscar_tarefa_banco(nome)

        if tarefa == None:
            raise ValueError ("Nao existe essa tarefa !")

        return {
            "message": "Tarefa encontrada com sucesso ! "
        }
    def criar_tarefa(self, )
        