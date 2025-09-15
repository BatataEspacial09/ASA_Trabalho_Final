from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app import crud, schemas, models
from app.database import get_db

router = APIRouter()

@router.post("/passagens/", response_model=schemas.Passagem)
async def create_passagem(passagem: schemas.PassagemCreate, db: AsyncSession = Depends(get_db)):
    db_passagem = await crud.get_passagem_by_numero(db, numero=passagem.numero)
    if db_passagem:
        raise HTTPException(status_code=400, detail="Número de passagem já registrado")
    
    # Verificar se o voo existe
    db_voo = await crud.get_voo(db, voo_id=passagem.voo_id)
    if not db_voo:
        raise HTTPException(status_code=404, detail="Voo não encontrado")
    
    # Verificar se o passageiro existe
    db_passageiro = await crud.get_passageiro(db, passageiro_id=passagem.passageiro_id)
    if not db_passageiro:
        raise HTTPException(status_code=404, detail="Passageiro não encontrado")
    
    return await crud.create_passagem(db=db, passagem=passagem)

@router.get("/passagens/", response_model=List[schemas.Passagem])
async def read_passagens(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    passagens = await crud.get_passagens(db, skip=skip, limit=limit)
    return passagens

@router.get("/passagens/{passagem_id}", response_model=schemas.Passagem)
async def read_passagem(passagem_id: int, db: AsyncSession = Depends(get_db)):
    db_passagem = await crud.get_passagem(db, passagem_id=passagem_id)
    if db_passagem is None:
        raise HTTPException(status_code=404, detail="Passagem não encontrada")
    return db_passagem

@router.put("/passagens/{passagem_id}", response_model=schemas.Passagem)
async def update_passagem(passagem_id: int, passagem: schemas.PassagemCreate, db: AsyncSession = Depends(get_db)):
    db_passagem = await crud.update_passagem(db, passagem_id=passagem_id, passagem=passagem)
    if db_passagem is None:
        raise HTTPException(status_code=404, detail="Passagem não encontrada")
    return db_passagem

@router.delete("/passagens/{passagem_id}")
async def delete_passagem(passagem_id: int, db: AsyncSession = Depends(get_db)):
    db_passagem = await crud.delete_passagem(db, passagem_id=passagem_id)
    if db_passagem is None:
        raise HTTPException(status_code=404, detail="Passagem não encontrada")
    return {"message": "Passagem deletada com sucesso"}