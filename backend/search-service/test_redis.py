import redis
import json

print("Starting Redis Test")

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

alert = {
    "service": "payment-service",
    "message": "TEST ALERT FROM REDIS"
}

redis_client.publish(
    "alerts",
    json.dumps(alert)
)

print("Test alert published")