from APP.repository.veiculo_repository import *

def create_service(data):
    result = create_veiculo(data)
    return {**data, "_id": str(result.inserted_id)}

def get_all_service():
    veiculos = get_all_veiculos()
    for v in veiculos:
        v["_id"] = str(v["_id"])
    return veiculos

def get_by_id_service(v_id):
    try:
        veiculo = get_veiculo_by_id(v_id)
        if veiculo:
            veiculo["_id"] = str(veiculo["_id"])
            return veiculo
        return {"error": "Não encontrado"}
    except:
        return {"error": "ID inválido"}

def update_service(v_id, data):
    update_veiculo(v_id, data)
    return {"message": "Atualizado com sucesso"}

def delete_service(v_id):
    try:
        result = delete_veiculo(v_id)
        if result.deleted_count == 0:
            return {"error": "Não encontrado"}
        return {"message": "Removido com sucesso"}
    except:
        return {"error": "ID inválido"}