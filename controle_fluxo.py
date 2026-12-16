# TEMPERATURA = int(input("Qual a temperatura atual em graus Celsius?: "))

# if TEMPERATURA >= 80:
#     print("ALERTA: Alta temperatura!")
# else:
#     print("Temperatura normal")

TEMPERATURA = int(input("Digite a temperatura da máquina: "))

while TEMPERATURA < 80:
    TEMPERATURA = TEMPERATURA + 5 #Ou TEMPERATURA += 5
    print("Monitorando equipamento ", TEMPERATURA)

print("Temperatura elevada")