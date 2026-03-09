
from kafka import KafkaProducer
import json,random,time

producer = KafkaProducer(
 bootstrap_servers="kafka:9092",
 value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

while True:
 transaction={
  "amount":random.randint(10,5000),
  "device_type":random.randint(0,2),
  "location":random.randint(0,5),
  "merchant":random.randint(0,10)
 }
 producer.send("transactions",transaction)
 print("Sent:",transaction)
 time.sleep(1)
