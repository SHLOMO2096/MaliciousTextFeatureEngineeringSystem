import os

import pymongo

host=os.getenv("MONGO_HOST", "mongodb+srv://IRGC:iraniraniran@iranmaldb.gurutam.mongodb.net/")
port=int(os.getenv("MONGO_PORT", 27017))
username=os.getenv("MONGO_INITDB_ROOT_USERNAME", "IRGC")
password=os.getenv("MONGO_INITDB_ROOT_PASSWORD", "iraniraniran")
db = os.getenv("MONGO_INITDB_DATABASE", "IranMalDB")
collection = os.getenv("MONGO_COLLECTION", "tweets")
client = pymongo.MongoClient(host=host, port=port, username=username, password=password)