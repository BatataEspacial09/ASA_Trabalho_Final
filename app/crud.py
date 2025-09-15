from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete
from app import models, schemas
from typing import List, Optional

# CRUD CompanhiaAerea
async def get_companhia(db: AsyncSession, companhia_id: int):
    result = await db.execute(
        select(models.CompanhiaAerea).filter(models.CompanhiaAerea.id == companhia_id)
    )
    return result.scalar_one_or_none()

async def get_companhia_by_codigo(db: AsyncSession, codigo: str):
    result = await db.execute(
        select(models.CompanhiaAerea).filter(models.CompanhiaAerea.codigo == codigo)
    )
    return result.scalar_one_or_none()

async def get_companhias(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(
        select(models.CompanhiaAerea).offset(skip).limit(limit)
    )
    return result.scalars().all()

async def create_companhia(db: AsyncSession, companhia: schemas.CompanhiaAereaCreate):
    db_companhia = models.CompanhiaAerea(**companhia.model_dump())
    db.add(db_companhia)
    await db.commit()
    await db.refresh(db_companhia)
    return db_companhia

# CRUD Aeronave
async def get_aeronave(db: AsyncSession, aeronave_id: int):
    result = await db.execute(
        select(models.Aeronave).filter(models.Aeronave.id == aeronave_id)
    )
    return result.scalar_one_or_none()

async def get_aeronaves(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(
        select(models.Aeronave).offset(skip).limit(limit)
    )
    return result.scalars().all()

async def create_aeronave(db: AsyncSession, aeronave: schemas.AeronaveCreate):
    db_aeronave = models.Aeronave(**aeronave.model_dump())
    db.add(db_aeronave)
    await db.commit()
    await db.refresh(db_aeronave)
    return db_aeronave

# CRUD Voo
async def get_voo(db: AsyncSession, voo_id: int):
    result = await db.execute(
        select(models.Voo).filter(models.Voo.id == voo_id)
    )
    return result.scalar_one_or_none()

async def get_voo_by_numero(db: AsyncSession, numero_voo: str):
    result = await db.execute(
        select(models.Voo).filter(models.Voo.numero_voo == numero_voo)
    )
    return result.scalar_one_or_none()

async def get_voos(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(
        select(models.Voo).offset(skip).limit(limit)
    )
    return result.scalars().all()

async def create_voo(db: AsyncSession, voo: schemas.VooCreate):
    db_voo = models.Voo(**voo.model_dump())
    db.add(db_voo)
    await db.commit()
    await db.refresh(db_voo)
    return db_voo

async def update_voo(db: AsyncSession, voo_id: int, voo: schemas.VooCreate):
    db_voo = await get_voo(db, voo_id)
    if db_voo:
        update_data = voo.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_voo, field, value)
        await db.commit()
        await db.refresh(db_voo)
    return db_voo

async def delete_voo(db: AsyncSession, voo_id: int):
    db_voo = await get_voo(db, voo_id)
    if db_voo:
        await db.delete(db_voo)
        await db.commit()
    return db_voo

# CRUD Passageiro
async def get_passageiro(db: AsyncSession, passageiro_id: int):
    result = await db.execute(
        select(models.Passageiro).filter(models.Passageiro.id == passageiro_id)
    )
    return result.scalar_one_or_none()

async def get_passageiro_by_cpf(db: AsyncSession, cpf: str):
    result = await db.execute(
        select(models.Passageiro).filter(models.Passageiro.cpf == cpf)
    )
    return result.scalar_one_or_none()

async def get_passageiros(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(
        select(models.Passageiro).offset(skip).limit(limit)
    )
    return result.scalars().all()

async def create_passageiro(db: AsyncSession, passageiro: schemas.PassageiroCreate):
    db_passageiro = models.Passageiro(**passageiro.model_dump())
    db.add(db_passageiro)
    await db.commit()
    await db.refresh(db_passageiro)
    return db_passageiro

# CRUD operations for Passagem
async def get_passagem(db: AsyncSession, passagem_id: int):
    result = await db.execute(
        select(models.Passagem).filter(models.Passagem.id == passagem_id)
    )
    return result.scalar_one_or_none()

async def get_passagem_by_numero(db: AsyncSession, numero: str):
    result = await db.execute(
        select(models.Passagem).filter(models.Passagem.numero == numero)
    )
    return result.scalar_one_or_none()

async def get_passagens(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(
        select(models.Passagem).offset(skip).limit(limit)
    )
    return result.scalars().all()

async def create_passagem(db: AsyncSession, passagem: schemas.PassagemCreate):
    db_passagem = models.Passagem(**passagem.model_dump())
    db.add(db_passagem)
    await db.commit()
    await db.refresh(db_passagem)
    return db_passagem

async def update_passagem(db: AsyncSession, passagem_id: int, passagem: schemas.PassagemCreate):
    db_passagem = await get_passagem(db, passagem_id)
    if db_passagem:
        update_data = passagem.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_passagem, field, value)
        await db.commit()
        await db.refresh(db_passagem)
    return db_passagem

async def delete_passagem(db: AsyncSession, passagem_id: int):
    db_passagem = await get_passagem(db, passagem_id)
    if db_passagem:
        await db.delete(db_passagem)
        await db.commit()
    return db_passagem