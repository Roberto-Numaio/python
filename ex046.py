#Crie um programa que Faça uma contagem regressiva de 10 até 0, com uma pausa de um segundo entre os números, terminando com uma mensagem de celebração.

from time import sleep
for c in range(10, -1, -1):
    print(c)
    sleep(1)
print('BUM! BUM! POOOW!')