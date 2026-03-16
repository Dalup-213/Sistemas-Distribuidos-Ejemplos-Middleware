import grpc
import servicio_pb2
import servicio_pb2_grpc

canal = grpc.insecure_channel("localhost:50051")
stub = servicio_pb2_grpc.SaludoStub(canal)

respuesta = stub.DecirHola(servicio_pb2.Solicitud(nombre="Eloy"))
print(respuesta.mensaje)