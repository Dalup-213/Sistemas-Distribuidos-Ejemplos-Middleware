"""
Implementación del contrato IDL tipo CORBA
Simulación usando Pyro5
"""

import Pyro5.api

@Pyro5.api.expose
class Calculadora:

    def sumar(self, a, b):
        return a + b

    def restar(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b


def main():
    daemon = Pyro5.api.Daemon()
    uri = daemon.register(Calculadora)

    print("Servidor CORBA simulado activo")
    print("URI del objeto:", uri)

    daemon.requestLoop()


if __name__ == "__main__":
    main()