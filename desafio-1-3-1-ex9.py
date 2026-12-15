PRODUTO_1 = {
    "Nome": "Teclado",
    "Preço": 120.50,
    "Categoria": "Periféricos",
    "Estoque": 10
}

PRODUTO_2 = {
    "Nome": "Mouse",
    "Preço": 40.00,
    "Categoria": "Periféricos",
    "Estoque": 21
}

PRODUTO_3 = {
    "Nome": "Monitor",
    "Preço": 200.00,
    "Categoria": "Dispositivo",
    "Estoque": 10
}

PRODUTOS = [PRODUTO_1, PRODUTO_2, PRODUTO_3]

# 1. Mostre o nome do primeiro produto:
print(PRODUTO_1["Nome"])

# 2. Mostre o preço do segundo produto:
print(PRODUTO_2["Preço"])

# 3. Altere o estoque do último produto para 9:
PRODUTO_3["Estoque"] = 9

# 4. Imprima a lista de dicionários atualizada no terminal:
print(PRODUTOS)
