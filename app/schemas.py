from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional, List
from enum import Enum

class StatusVoo(str, Enum):
    PROGRAMADO = "programado"
    EMBARCANDO = "embarcando"
    CANCELADO = "cancelado"
    PARTIU = "partiu"
    ATERRISSADO = "aterrissado"
    ATRASADO = "atrasado"

class ClassePassagem(str, Enum):
    ECONOMICA = "economica"
    EXECUTIVA = "executiva"
    PRIMEIRA = "primeira"

class StatusPassagem(str, Enum):
    RESERVADA = "reservada"
    CONFIRMADA = "confirmada"
    EMBARCADA = "embarcada"
    CANCELADA = "cancelada"
    CONCLUIDA = "concluida"

class CompanhiaAereaBase(BaseModel):
    codigo: str
    nome: str

class CompanhiaAereaCreate(CompanhiaAereaBase):
    pass

class CompanhiaAerea(CompanhiaAereaBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)

class AeronaveBase(BaseModel):
    modelo: str
    capacidade: int
    companhia_id: int

class AeronaveCreate(AeronaveBase):
    pass

class Aeronave(AeronaveBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)

class VooBase(BaseModel):
    numero_voo: str
    companhia_id: int
    aeronave_id: int
    origem: str
    destino: str
    partida_prevista: datetime
    chegada_prevista: datetime
    partida_real: Optional[datetime] = None
    chegada_real: Optional[datetime] = None
    status: StatusVoo = StatusVoo.PROGRAMADO
    portao: Optional[str] = None

class VooCreate(VooBase):
    pass

class Voo(VooBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)

class PassageiroBase(BaseModel):
    nome: str
    cpf: str
    email: str
    telefone: str

class PassageiroCreate(PassageiroBase):
    pass

class Passageiro(PassageiroBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)

class PassagemBase(BaseModel):
    numero: str
    voo_id: int
    passageiro_id: int
    assento: str
    classe: ClassePassagem = ClassePassagem.ECONOMICA
    preco: float
    status: StatusPassagem = StatusPassagem.RESERVADA

class PassagemCreate(PassagemBase):
    pass

class Passagem(PassagemBase):
    id: int
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    
    model_config = ConfigDict(from_attributes=True)

class VooCompleto(Voo):
    companhia: Optional[CompanhiaAerea] = None
    aeronave: Optional[Aeronave] = None
    passagens: List[Passagem] = []

class PassagemCompleta(Passagem):
    voo: Optional[Voo] = None
    passageiro: Optional[Passageiro] = None