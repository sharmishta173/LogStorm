from fastapi import FastAPI, Query, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from elasticsearch import Elasticsearch
import redis
import asyncio
import json

app = FastAPI()

# Elasticsearch
es = Elasticsearch(
    "http://localhost:9200"
)

# Redis
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

print("Connected to Redis")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# HOME
@app.get("/")
def home():

    return {
        "status": "Search Service Running"
    }

# SEARCH LOGS API
@app.get("/search")
def search_logs(
    level: str = Query(default=None),
    service: str = Query(default=None),
    q: str = Query(default=None)
):

    must_conditions = []

    if level:
        must_conditions.append({
            "match": {
                "level": level
            }
        })

    if service:
        must_conditions.append({
            "match": {
                "service": service
            }
        })

    if q:
        must_conditions.append({
            "match": {
                "message": q
            }
        })

    query = {
        "query": {
            "bool": {
                "must": must_conditions
            }
        },
        "size": 50,
        "sort": [
            {
                "timestamp": {
                    "order": "desc"
                }
            }
        ]
    }

    response = es.search(
        index="logs",
        body=query
    )

    hits = [
        hit["_source"]
        for hit in response["hits"]["hits"]
    ]

    return {
        "status": "success",
        "count": len(hits),
        "data": hits
    }

# ALERT HISTORY API
@app.get("/alerts")
def get_alerts():

    alerts = redis_client.lrange(
        "alert_history",
        0,
        20
    )

    parsed_alerts = [

        json.loads(alert)

        for alert in alerts
    ]

    return {
        "count": len(parsed_alerts),
        "data": parsed_alerts
    }

# LIVE LOG WEBSOCKET
@app.websocket("/ws/logs")
async def websocket_logs(websocket: WebSocket):

    await websocket.accept()

    print("Logs websocket connected")

    try:

        while True:

            response = es.search(
                index="logs",
                query={
                    "match_all": {}
                },
                size=10,
                sort=[
                    {
                        "timestamp": {
                            "order": "desc"
                        }
                    }
                ]
            )

            hits = [
                hit["_source"]
                for hit in response["hits"]["hits"]
            ]

            await websocket.send_json(hits)

            await asyncio.sleep(2)

    except WebSocketDisconnect:

        print("Logs websocket disconnected")

    except Exception as e:

        print("Logs websocket error:", str(e))

# LIVE ALERT WEBSOCKET
@app.websocket("/ws/alerts")
async def websocket_alerts(websocket: WebSocket):

    await websocket.accept()

    print("Alerts websocket connected")

    pubsub = redis_client.pubsub()

    pubsub.subscribe("alerts")

    try:

        while True:

            message = pubsub.get_message(
                ignore_subscribe_messages=True
            )

            if message:

                print("ALERT RECEIVED")

                data = json.loads(message["data"])

                await websocket.send_json(data)

            await asyncio.sleep(0.1)

    except WebSocketDisconnect:

        print("Alerts websocket disconnected")

    except Exception as e:

        print("Alerts websocket error:", str(e))