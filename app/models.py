from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Boolean, Numeric, Text, Enum
from sqlalchemy.orm import relationship
from app.database import BaseModel, Base
import enum

class StatusVoo(enum.Enum):
    PROGRAMADO = "programado"
    EMBARCANDO = "embarcando"
    CANCELADO = "cancelado"
    PARTIU = "partiu"
    ATERRISSADO = "aterrissado"
    ATRASADO = "atrasado"

class ClassePassagem(enum.Enum):
    ECONOMICA = "economica"
    EXECUTIVA = "executiva"
    PRIMEIRA = "primeira"

class StatusPassagem(enum.Enum):
    RESERVADA = "reservada"
    CONFIRMADA = "confirmada"
    EMBARCADA = "embarcada"
    CANCELADA = "cancelada"
    CONCLUIDA = "concluida"

class CompanhiaAerea(Base):
    __tablename__ = "companhias_aereas"
    
    id = Column(Integer, primary_key=True, index=True)
    
    codigo = Column(String(2), unique=True, index=True, nullable=False)
    nome = Column(String(100), nullable=False)
    
    voos = relationship("Voo", back_populates="companhia")

class Aeronave(Base):
    __tablename__ = "aeronaves"
    
    id = Column(Integer, primary_key=True, index=True)
    modelo = Column(String(50), nullable=False)
    capacidade = Column(Integer, nullable=False)
    companhia_id = Column(Integer, ForeignKey("companhias_aereas.id"))
    companhia = relationship("CompanhiaAerea")
    voos = relationship("Voo", back_populates="aeronave")

class Voo(Base):
    __tablename__ = "voos"
    
    id = Column(Integer, primary_key=True, index=True)
    numero_voo = Column(String(10), unique=True, index=True, nullable=False)
    companhia_id = Column(Integer, ForeignKey("companhias_aereas.id"))
    aeronave_id = Column(Integer, ForeignKey("aeronaves.id"))
    origem = Column(String(100), nullable=False)
    destino = Column(String(100), nullable=False)
    partida_prevista = Column(DateTime, nullable=False)
    chegada_prevista = Column(DateTime, nullable=False)
    partida_real = Column(DateTime, nullable=True)
    chegada_real = Column(DateTime, nullable=True)
    status = Column(Enum(StatusVoo), default=StatusVoo.PROGRAMADO)
    portao = Column(String(10))
    
    companhia = relationship("CompanhiaAerea", back_populates="voos")
    aeronave = relationship("Aeronave", back_populates="voos")
    passagens = relationship("Passagem", back_populates="voo")

class Passageiro(Base):
    __tablename__ = "passageiros"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    cpf = Column(String(11), unique=True, index=True, nullable=False)
    email = Column(String(100), nullable=False)
    telefone = Column(String(15), nullable=False)
    
    passagens = relationship("Passagem", back_populates="passageiro")

class Passagem(Base):
    __tablename__ = "passagens"
    
    id = Column(Integer, primary_key=True, index=True)
    numero = Column(String(10), unique=True, index=True, nullable=False)
    voo_id = Column(Integer, ForeignKey("voos.id"))
    passageiro_id = Column(Integer, ForeignKey("passageiros.id"))
    assento = Column(String(4), nullable=False)
    classe = Column(Enum(ClassePassagem), default=ClassePassagem.ECONOMICA)
    preco = Column(Numeric(10, 2), nullable=False)
    status = Column(Enum(StatusPassagem), default=StatusPassagem.RESERVADA)
    
    voo = relationship("Voo", back_populates="passagens")
    passageiro = relationship("Passageiro", back_populates="passagens")