import os
from pymongo import MongoClient 



MONGODB_CONNECTION_STRING = os.environ.get('mongodb_connection_string')
MONGODB_DATABASE_NAME = os.environ.get('mongodb_database_name')
MONGODB_COLLECTION_NAME = os.environ.get('mongodb_collection_name', 'productsV2')

async def fetchDocument(offer_id: int):
    try:
        mongo_client = MongoClient(MONGODB_CONNECTION_STRING)
        database = mongo_client[MONGODB_DATABASE_NAME]
        collection = database[MONGODB_COLLECTION_NAME]
        document = collection.find_one({"offer_id": offer_id})
        print(f"Fetched document: {document}")
        return document
    except Exception as e:
        print(f"Error:in fetchDocument {e}")
        return None