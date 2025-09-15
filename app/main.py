from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import voos, passagens

app = FastAPI(
    title="Sistema de Gerenciamento de Aeroporto",
    description="API para gerenciamento de voos e passagens de aeroporto",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(voos.router, prefix="/api/v1", tags=["voos"])
app.include_router(passagens.router, prefix="/api/v1", tags=["passagens"])

@app.get("/")
async def root():
    return {"message": "Sistema de Gerenciamento de Aeroporto API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}