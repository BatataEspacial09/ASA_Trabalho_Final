import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import asyncio
from app.database import engine, Base
from app.models import CompanhiaAerea, Aeronave, Voo, Passageiro, Passagem
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import datetime, timedelta

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    async with AsyncSession(engine) as session:

        result = await session.execute(select(CompanhiaAerea))
        if result.scalars().first():
            print("Dados já existem, pulando criação...")
            return
    
        companhias = [
            CompanhiaAerea(codigo="LA", nome="LATAM Airlines"),
            CompanhiaAerea(codigo="G3", nome="Gol Linhas Aéreas"),
            CompanhiaAerea(codigo="AZ", nome="Azul Linhas Aéreas")
        ]
        
        session.add_all(companhias)
        await session.commit()
    
        aeronaves = [
            Aeronave(modelo="Boeing 737", capacidade=180, companhia_id=1),
            Aeronave(modelo="Airbus A320", capacidade=150, companhia_id=2),
            Aeronave(modelo="Embraer E195", capacidade=120, companhia_id=3)
        ]
        
        session.add_all(aeronaves)
        await session.commit()

        now = datetime.utcnow()
        voos = [
            Voo(
                numero_voo="LA1234",
                companhia_id=1,
                aeronave_id=1,
                origem="GRU",
                destino="GIG",
                partida_prevista=now + timedelta(hours=2),
                chegada_prevista=now + timedelta(hours=3),
                portao="A12"
            ),
            Voo(
                numero_voo="G3567",
                companhia_id=2,
                aeronave_id=2,
                origem="GIG",
                destino="BSB",
                partida_prevista=now + timedelta(hours=4),
                chegada_prevista=now + timedelta(hours=6),
                portao="B05"
            )
        ]
        
        session.add_all(voos)
        await session.commit()
        
        passageiros = [
            Passageiro(
                nome="João Silva",
                cpf="12345678901",
                email="joao.silva@email.com",
                telefone="11999999999"
            ),
            Passageiro(
                nome="Maria Santos",
                cpf="10987654321",
                email="maria.santos@email.com",
                telefone="11888888888"
            )
        ]
        
        session.add_all(passageiros)
        await session.commit()
        
        passagens_data = [
            Passagem(
                numero="LA1234-001",
                voo_id=1,
                passageiro_id=1,
                assento="12A",
                preco=350.00
            ),
            Passagem(
                numero="G3567-001",
                voo_id=2,
                passageiro_id=2,
                assento="08C",
                preco=650.00
            )
        ]
        
        session.add_all(passagens_data)
        await session.commit()
        
        print("Database initialized with sample data!")

if __name__ == "__main__":
    asyncio.run(init_db())