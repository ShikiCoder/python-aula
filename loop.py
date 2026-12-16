#NUMERO = 1

#while NUMERO <= 60:
#    print(NUMERO)
#    #NUMERO = NUMERO + 1
#    NUMERO += 1

PRODUTO = {
    "Nome": "Televisão",
    "Valor": 240.00
}

PRODUTO2 = {
    "Nome": "Controle",
    "Valor": 30.00
}

COMPRAS = ["Arroz", "Feijão", "Farinha", "Salada", "Ovos"]
LISTA_DE_PRODUTO = [PRODUTO, PRODUTO2]

# print(COMPRAS[0],COMPRAS[1],COMPRAS[2],COMPRAS[3])
# print("Comi" + COMPRAS[1] + " hoje.")
# print(COMPRAS[2])
# print(COMPRAS[3])

# len(COMPRAS)

# for ALIMENTO in COMPRAS:
    #print(ALIMENTO)
    # print(f"comi {ALIMENTO} hoje.")

for NUMERO in range(2):
    print(LISTA_DE_PRODUTO[NUMERO]["Nome"], LISTA_DE_PRODUTO)