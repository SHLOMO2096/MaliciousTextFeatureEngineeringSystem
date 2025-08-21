import pymongo
import pandas
from pymongo import MongoClient

from app import config


class DAL:
    @staticmethod
    def connector():
        uri = config.host
        client = MongoClient(uri)
        db = client["IranMalDB"]
        return db

    @staticmethod
    def collection():
        db = DAL.connector()
        collection = db["tweets"]
        data = list(collection.find({},{"_id":0}))
        return data



if __name__ == "__main__":
    print(DAL.collection())