#crie um programa que Leia o nome e o peso de várias pessoas, armazenando os dados numa lista composta. Apresente a quantidade de pessoas registadas, o maior e o menor peso e as pessoas correspondentes.

temp = []
princ = []
maior = menor = 0

while True:
    temp.append(str(input('Nome: ')))
    temp.append(float(input('Peso: ')))
    if len(princ) == 0:
        maior = menor = temp[1]
    else:
        if temp[1] > maior:
            maior = temp[1]
        if temp[1] < menor:
            menor = temp[1]
    princ.append(temp[:])
    temp.clear()
    resp = str(input('Quer continuar? [S/N] '))
    if resp in 'Nn':
        break
print('-=-'*30)
print('Foram cadastradas {} pessoas.'.format(len(princ)))
print('O maior peso foi de {}kg. Pessoas com esse peso:'.format(maior))
for p in princ:
    if p[1] == maior:
        print(f' [{p[0]}]', end=' ')
print()
print('O menor peso foi de {}kg. Pessoas com esse peso:'.format(menor))
for p in princ:
    if p[1] == menor:
        print(f' [{p[0]}]', end=' ')
