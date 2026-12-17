ALERTA = "ALERTA"
NORMAL = "NORMAL"

LISTA_EQUIPAMENTOS = {
    {"nome": "Servidor 01", "temperatura": 25, "umidade": 50},
    {"nome": "Servidor 02", "temperatura": 32, "umidade": 55},
    {"nome": "Servidor 03", "temperatura": 27, "umidade": 75},
    {"nome": "Servidor 04", "temperatura": 28, "umidade": 60},
}

# Desafio final: adicionando o quinto equipamento
LISTA_EQUIPAMENTOS.append({"nome": "Servidor 05", "temperatura": 35, "umidade": 80})

for EQUIPAMENTO in LISTA_EQUIPAMENTOS:
    if EQUIPAMENTO["temperatura"] > 30 or EQUIPAMENTO["umidade"] > 70:
        EQUIPAMENTO["status"] = ALERTA
    else:
        EQUIPAMENTO["status"] = NORMAL

    print(f"{EQUIPAMENTO['nome']} - {EQUIPAMENTO['status']}")