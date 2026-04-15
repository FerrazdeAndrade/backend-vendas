from APP.database import collection
from bson import ObjectId

def create_veiculo(data):
    return collection.insert_one(data)

def get_all_veiculos():
    return list(collection.find())

def get_veiculo_by_id(v_id):
    return collection.find_one({"_id": ObjectId(v_id)})

def update_veiculo(v_id, data):
    return collection.update_one({"_id": ObjectId(v_id)}, {"$set": data})

def delete_veiculo(v_id):
    return collection.delete_one({"_id": ObjectId(v_id)})