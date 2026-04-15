from pymongo import MongoClient
import os

# No Docker, o host é o nome do serviço no docker-compose ('mongodb')
MONGO_URL = os.getenv("MONGO_URL", "mongodb://mongodb:27017")

client = MongoClient(MONGO_URL)
db = client["veiculos_db"]
collection = db["veiculos"]