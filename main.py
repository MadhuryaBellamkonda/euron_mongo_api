from fastapi import FastAPI
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
from dotenv import load_dotenv
load_dotenv()
MONGO_URI=os.getenv("MONGO_URI")
print("🔍 Loaded MONGO URI =", MONGO_URI) 
client=AsyncIOMotorClient(MONGO_URI)
db=client["euron"]
collection_object=db["euron_coll"]

# creating api

app=FastAPI()

# pydantic class creation

class eurondata(BaseModel):
    name: str
    phone: int
    city: str
    course: str

@app.post("/euron/insert")

# function for inserting data via api
async def euron_data_insert_helper(data: eurondata):

    result=await collection_object.insert_one(data.dict())
    return str(result.inserted_id)


# function to get /read the data via api

def euron_helper (doc):
    doc["id"]=str(doc["_id"])
    del doc["_id"]
    return doc

@app.get("/euron/getdata")
async def get_euron_data():
    items=[]
    cursor=collection_object.find({})
    async for document in cursor:
        items.append(euron_helper(document))
    return items


    



