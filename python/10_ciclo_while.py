poder=2000
while poder<10000:
    print("Vegeta está entrenando")
    poder+=2000
print("!Vegeta alcanzó su objetivo")

while poder>0:
    print("Majin Buy tiene ", poder, " de poder")
    poder-=500

print("Majin buu quedó sin energía")


print("Continue y Break")
dia = 0
while dia <0:
    dia+=1
    if dia == 4:
        prin("Día 4: gohan estudia")
        continue
    print("Dia ", dia, " Gohan entrena")
    if dia ==8:
        print("Fin del sistema")
        break