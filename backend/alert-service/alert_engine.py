from kafka import KafkaConsumer
from datetime import datetime, timedelta
import json
import redis

# REDIS CONNECTION
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

# KAFKA CONSUMER
consumer = KafkaConsumer(
    "raw-logs",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

print("Alert Engine Running...")

error_logs = []

while True:

    for message in consumer:

        log = message.value

        # ONLY PROCESS ERRORS
        if log["level"] == "ERROR":

            error_logs.append({
                "timestamp": datetime.utcnow(),
                "service": log["service"]
            })

            now = datetime.utcnow()

            # LAST 60 SECONDS
            recent_errors = [

                e for e in error_logs

                if now - e["timestamp"] < timedelta(seconds=60)
            ]

            # ALERT THRESHOLD
            if len(recent_errors) >= 5:

                alert = {
                    "service": log["service"],
                    "level": "CRITICAL",
                    "message": f"High error rate detected: {len(recent_errors)} errors in last 60 seconds",
                    "timestamp": now.isoformat()
                }

                print("ALERT GENERATED")
                print(alert)

                # REALTIME PUBSUB
                redis_client.publish(
                    "alerts",
                    json.dumps(alert)
                )

                # PERSIST ALERT HISTORY
                redis_client.lpush(
                    "alert_history",
                    json.dumps(alert)
                )

                # KEEP ONLY LATEST 50 ALERTS
                redis_client.ltrim(
                    "alert_history",
                    0,
                    49
                )

                print("ALERT SENT TO REDIS")