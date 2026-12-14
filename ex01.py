#IDADE = input("Digite sua idade: ")
#print(IDADE + 5) -> A variável "IDADE" sai como texto, enquanto o 5 é um valor inteiro, então não conseguem se somar

#IDADE = int(input("Digite sua idade: "))
#print(IDADE + 5) #-> A soma dá certo, porque ambos os valores são inteiros

#ALTURA = float(input("Digite sua altura: "))
#print(ALTURA + 5) #-> Nesse caso são números que podem ter casas decimais

#IDADE = 25
#MENSAGEM = "Tenho " + str(IDADE) + " anos."
#print(MENSAGEM) -> Vai dizer o exato valor da variável "IDADE", somente como texto

#ESTUDANDO = bool(int(input("Está estudando Python? 1 - Sim | 0 - Não: ")))
#print(ESTUDANDO) -> Retorna o valor em Verdadeiro ou Falso

#NOME - str
#IDADE - int
#ALTURA - float
#ESTUDANDO_PYTHON - Booleano 

NOME = "Carlos"
IDADE = 15
ALTURA = 1.75
ESTUDANDO_PYTHON = False

print(type(NOME))
print(IDADE)
print(ALTURA)
print(ESTUDANDO_PYTHON)