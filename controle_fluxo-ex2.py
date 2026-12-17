TEMPERATURA = int(input("Digite a temperatura da máquina: "))

while TEMPERATURA < 80:
    TEMPERATURA = TEMPERATURA + 5 #Ou TEMPERATURA += 5
    print("Monitorando equipamento... ", TEMPERATURA, "°C")

print("Temperatura elevada")