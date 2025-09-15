from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app import crud, schemas, models
from app.database import get_db

router = APIRouter()

@router.post("/voos/", response_model=schemas.Voo)
async def create_voo(voo: schemas.VooCreate, db: AsyncSession = Depends(get_db)):
    db_voo = await crud.get_voo_by_numero(db, numero_voo=voo.numero_voo)
    if db_voo:
        raise HTTPException(status_code=400, detail="Número de voo já registrado")
    return await crud.create_voo(db=db, voo=voo)

@router.get("/voos/", response_model=List[schemas.Voo])
async def read_voos(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    voos = await crud.get_voos(db, skip=skip, limit=limit)
    return voos

@router.get("/voos/{voo_id}", response_model=schemas.Voo)
async def read_voo(voo_id: int, db: AsyncSession = Depends(get_db)):
    db_voo = await crud.get_voo(db, voo_id=voo_id)
    if db_voo is None:
        raise HTTPException(status_code=404, detail="Voo não encontrado")
    return db_voo

@router.put("/voos/{voo_id}", response_model=schemas.Voo)
async def update_voo(voo_id: int, voo: schemas.VooCreate, db: AsyncSession = Depends(get_db)):
    db_voo = await crud.update_voo(db, voo_id=voo_id, voo=voo)
    if db_voo is None:
        raise HTTPException(status_code=404, detail="Voo não encontrado")
    return db_voo

@router.delete("/voos/{voo_id}")
async def delete_voo(voo_id: int, db: AsyncSession = Depends(get_db)):
    db_voo = await crud.delete_voo(db, voo_id=voo_id)
    if db_voo is None:
        raise HTTPException(status_code=404, detail="Voo não encontrado")
    return {"message": "Voo deletado com sucesso"}