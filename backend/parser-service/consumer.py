from kafka import KafkaConsumer
from elasticsearch import Elasticsearch
import json
from datetime import datetime, UTC

consumer = KafkaConsumer(
    "raw-logs",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda x: json.loads(x.decode("utf-8"))
)

es = Elasticsearch("http://localhost:9200")

print("Parser Service Running...")

for message in consumer:

    log = message.value

    enriched_log = {
        "timestamp": datetime.now(UTC).isoformat(),
        "service": log.get("service"),
        "level": log.get("level"),
        "message": log.get("message")
    }

    es.index(
        index="logs",
        document=enriched_log
    )

    print("Indexed:", enriched_log)