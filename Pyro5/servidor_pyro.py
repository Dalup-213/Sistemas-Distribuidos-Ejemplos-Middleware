import Pyro5.api

@Pyro5.api.expose
class Calculadora:
    def sumar(self, a, b):
        return a + b

daemon = Pyro5.api.Daemon()
uri = daemon.register(Calculadora)
print("URI:", uri)
daemon.requestLoop()