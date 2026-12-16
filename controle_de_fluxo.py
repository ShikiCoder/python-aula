# Operadores de comparação
# == , => , =< , != , < , >,

#print(10 == 10)
#print(10 != 10)
#print(10 > 11)
#print(10 < 11)
#print(10 <= 11)
#print(10 >= 15)
#print("Indi0" == "Indio")
#print(10 == "Indio")

# Condicionais
# if, else, elif
#print(bool(1))

#if 10 == 10:
#    print("Entrou no if.")

#elif 10 == 10:
#    print("Entrou no elif")

#else
#    print("Entre no else.")

# Cinema e o filme é para 18 anos
# se tiver 18 anos, pode entrar
# se não tiver 18 anos, somente com acompanhante
# Não pode entrar.

IDADE = 18
ACOMPANHANTE = True

if IDADE >= 18:
    print("Liberado sem acompanhante")

elif IDADE <= 18:
    if IDADE >= 12:
        print("Somente com acompanhante!")

else:
    print("Não pode entrar!")