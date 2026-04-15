from fastapi import FastAPI
from APP.routes.veiculo_routes import router as veiculo_router

app = FastAPI(title="Sistema de Vendas de Veículos")

app.include_router(veiculo_router)

@app.get("/")
def home():
    return {"status": "Backend Vendas Ativo"}