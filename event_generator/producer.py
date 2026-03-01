import json
# from kafka import KafkaProducer

class EventProducer:
    def __init__(self, kafka_enabled=False):
        self.kafka_enabled = kafka_enabled

        # if kafka_enabled:
        #     self.producer = KafkaProducer(
        #         bootstrap_servers='localhost:9092',
        #         value_serializer=lambda v: json.dumps(v).encode('utf-8')
        #     )

    def send(self, event):
        if self.kafka_enabled:
            # self.producer.send("user_events", event)
            pass
        else:
            print(json.dumps(event, indent=2))