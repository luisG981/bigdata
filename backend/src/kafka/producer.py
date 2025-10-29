import os
import json
from kafka import KafkaProducer

BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "kafka-techstore:9092")
TOPIC = os.getenv("KAFKA_TOPIC", "ventas")
_producer = None

def _get_producer():
    global _producer
    if _producer is None:
        _producer = KafkaProducer(
            bootstrap_servers=BOOTSTRAP,
            value_serializer=lambda v: json.dumps(v).encode("utf-8")
        )
    return _producer


def send_sale(payload: dict):
    p = _get_producer()
    p.send(TOPIC, payload)
    p.flush()
