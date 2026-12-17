SENSORES = {
    "Sensor 01": 25,
    "Sensor 02": 31,
    "Sensor 03": 24,
    "Sensor 04": 35,
}

SENSORES["Sensor 05"] = 28
SENSORES["Sensor 06"] = 33
SENSORES["Sensor 07"] = 22

ALERTA = "ALERTA"
OK = "OK"

for NOME, TEMPERATURA in SENSORES.items():
    if TEMPERATURA > 30:
        print(f"{NOME} - {ALERTA}")
    else:
        print(f"{NOME} - {OK}")