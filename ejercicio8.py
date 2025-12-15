import json

equipos = [
    {
        "nombre": "Universitario",
        "pais": "Perú",
        "nivelAtaque": 85,
        "nivelDefensa": 80
    },
    {
        "nombre": "River Plate",
        "pais": "Argentina",
        "nivelAtaque": 90,
        "nivelDefensa": 88
    },
    {
        "nombre": "Real Madrid",
        "pais": "España",
        "nivelAtaque": 95,
        "nivelDefensa": 92
    }
]

json_texto = json.dumps(equipos, indent=4, ensure_ascii=False)
print(json_texto)
