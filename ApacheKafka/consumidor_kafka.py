from kafka import KafkaConsumer

consumer = KafkaConsumer('tema1', bootstrap_servers='localhost:9092')

for mensaje in consumer:
    print(mensaje.value.decode())