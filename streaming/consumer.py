
from kafka import KafkaConsumer
import json,requests

consumer=KafkaConsumer(
 "transactions",
 bootstrap_servers="kafka:9092",
 value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

for message in consumer:
 data=message.value
 r=requests.post("http://api:8000/predict",json=data)
 print("Prediction:",r.json())
