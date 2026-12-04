#crie um programa que Leia vários números e armazene-os numa lista, sem adicionar valores que já existam. No final, apresente os números introduzidos.

listanum = list()

while True:
    n = int(input('Digite um valor: '))
    if n not in listanum:
        listanum.append(n)
        print('Valor adicionado com sucesso!')
    else:
        print('Valor duplicado! Não vou adicionar.')
    r = str(input('Quer continuar? [S/N] '))
    if r in 'Nn':
        break
print('-=' * 30)
print(f'Você digitou os valores {sorted(listanum)}')
