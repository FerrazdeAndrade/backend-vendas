from fastapi import APIRouter
from APP.schemas.veiculo_schema import Veiculo, VeiculoCreate, VeiculoUpdate
from APP.services.veiculo_service import *

router = APIRouter(prefix="/veiculos", tags=["Veículos"])
# ... restante do código