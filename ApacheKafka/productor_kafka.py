
from kafka import KafkaProducer

producer = KafkaProducer(bootstrap_servers='localhost:9092')
producer.send('tema1', b'Hola Kafka cara de bola')
producer.flush()