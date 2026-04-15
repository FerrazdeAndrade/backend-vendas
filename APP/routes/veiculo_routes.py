from fastapi import APIRouter
from APP.schemas.veiculo_schema import Veiculo, VeiculoCreate, VeiculoUpdate
from APP.services.veiculo_service import *

router = APIRouter(prefix="/veiculos", tags=["Veículos"])

@router.get("/")
def list_veiculos():
    return get_all_service()

@router.post("/")
def add_veiculo(veiculo: VeiculoCreate):
    return create_service(veiculo.dict())

@router.get("/{v_id}")
def get_veiculo(v_id: str):
    return get_by_id_service(v_id)

@router.put("/{v_id}")
def edit_veiculo(v_id: str, veiculo: VeiculoUpdate):
    return update_service(v_id, veiculo.dict(exclude_unset=True))

@router.delete("/{v_id}")
def remove_veiculo(v_id: str):
    return delete_service(v_id)