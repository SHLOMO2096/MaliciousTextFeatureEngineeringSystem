import pymongo
import pandas as pd
from pymongo import MongoClient

from app import config


class DAL:
    @staticmethod
    def connector():
        # uri = f"mongodb://{config.username}:{config.password}@{config.db}.gurutam.mongodb.net/"
        # client = MongoClient(uri)
        # db = client[config.db]
        uri = config.host
        client = MongoClient(uri)
        db = client["IranMalDB"]
        return db

    @staticmethod
    def collection():
        db = DAL.connector()
        collection = db[config.collection]
        data = collection.find({},{"_id": 0})
        df = pd.DataFrame(data)
        return df



if __name__ == "__main__":
    print(DAL.collection().head())