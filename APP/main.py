from fastapi import FastAPI
from APP.routes.veiculo_routes import router as veiculo_router

app = FastAPI(title="Gestão de Vendas de Veículos")

app.include_router(veiculo_router)

@app.get("/")
def home():
    return {"status": "Sistema de Gestão de Veículos Ativo"}