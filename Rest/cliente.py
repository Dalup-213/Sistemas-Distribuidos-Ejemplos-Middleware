import requests

respuesta = requests.get("http://localhost:5000/saludo")
print(respuesta.json())