from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")

client = MongoClient(MONGODB_URI)

db = client["adtech_ai_copilot"]

documents_collection = db["documents"]

def test_connection():
    try:
        client.admin.command("ping")
        print("MongoDB connected successfully!")
    except Exception as e:
        print("MongoDB connection failed:", e)

def insert_documents(documents, file_name):
    documents_collection.delete_many({
        "file_name": file_name
    })

    if documents:
        for document in documents:
            document["file_name"] = file_name

        documents_collection.insert_many(documents)

        print("Documents stored successfully!")

def get_documents(file_name):
    documents = list(
        documents_collection.find(
            {"file_name": file_name},
            {"_id": 0}
        )
    )

    return documents