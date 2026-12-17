ALERTA = "ALERTA"
NORMAL = "NORMAL"

LISTA_EQUIPAMENTOS = {
    {"nome": "Equipamento 01", "temperatura": 25},
    {"nome": "Equipamento 02", "temperatura": 32},
    {"nome": "Equipamento 03", "temperatura": 28},
    {"nome": "Equipamento 04", "temperatura": 35},
}

LISTA_EQUIPAMENTOS.append({"nome": "Equipamento 05", "temperatura": 29})
LISTA_EQUIPAMENTOS.append({"nome": "Equipamento 06", "temperatura": 34})

LISTA_EQUIPAMENTOS[0]["temperatura"] = 31

for EQUIPAMENTO in LISTA_EQUIPAMENTOS:
    if EQUIPAMENTO["temperatura"] > 30:
        EQUIPAMENTO["status"] = ALERTA
    else:
        EQUIPAMENTO["status"] = NORMAL

    print(f"{EQUIPAMENTO['nome']} - {EQUIPAMENTO['status']}")