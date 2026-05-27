from fastapi import FastAPI
from pydantic import BaseModel
from kafka import KafkaProducer
import json

app = FastAPI()

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

class LogEvent(BaseModel):
    service: str
    level: str
    message: str

@app.get("/")
def home():
    return {
        "status": "LogStorm API Running"
    }

@app.post("/logs")
async def ingest_log(log: LogEvent):

    producer.send(
        "raw-logs",
        {
            "service": log.service,
            "level": log.level,
            "message": log.message
        }
    )

    return {
        "status": "queued",
        "data": log.dict()
    }