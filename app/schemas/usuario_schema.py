from pydantic import BaseModel, ConfigDict

class UsuarioRequest(BaseModel):
    nome: str
    senha: str
    
class UsuarioResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id : str
    nome: str