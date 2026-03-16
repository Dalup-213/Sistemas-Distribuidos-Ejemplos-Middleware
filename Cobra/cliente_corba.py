"""
Cliente que usa el contrato IDL simulado
"""

import Pyro5.api

uri = input("Pega el URI del servidor: ")

calculadora = Pyro5.api.Proxy(uri)

print("Sumar 10 + 5 =", calculadora.sumar(10, 5))
print("Restar 10 - 5 =", calculadora.restar(10, 5))
print("Multiplicar 10 * 5 =", calculadora.multiplicar(10, 5))