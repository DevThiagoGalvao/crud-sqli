from pydantic import BaseModel, ConfigDict
from datetime import datetime

class ProdutoCreate(BaseModel):
    nome: str
    descricao: str | None
    preco: float

class ProdutoResponse(BaseModel):
    id: int
    nome: str
    descricao: str | None = None
    preco: float 
    criado_em: datetime

model_config = ConfigDict(from_attributes=True)