import json

with open("usuarios.json", "r") as archivo:
    datos = json.load(archivo)

peruanos = [u for u in datos if u["pais"] == "Peru"]

with open("peruanos.json", "w") as archivo_salida:
    json.dump(peruanos, archivo_salida, indent=4)

print("Usuarios peruanos encontrados:", len(peruanos))
