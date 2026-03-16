import pika

conexion = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
canal = conexion.channel()

canal.queue_declare(queue='cola')

canal.basic_publish(exchange='', routing_key='cola', body='Hola cara de bolaaa')
print("Mensaje enviado")

conexion.close()