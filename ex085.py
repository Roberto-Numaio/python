#Crie um programa que Leia vários números e armazene-os numa lista principal. Separe-os em duas listas: uma com os pares e outra com os ímpares.

num = [[], []]
valor = 0

for c in range(1, 8):
    valor = int(input(f'Digite o {c}º valor: '))
    if valor % 2 == 0:
        num[0].append(valor)
    else:
        num[1].append(valor)
print('-='*30)
num[0].sort()
num[1].sort()
print(f'Os valores Pares digitados foram: {num[0]}')
print(f'Os valores Impares digitados foram: {num[1]}')
