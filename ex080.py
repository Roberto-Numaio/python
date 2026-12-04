#Crie um programa que Leia cinco números e insira-os numa lista mantendo a ordem crescente, sem permitir valores repetidos.

lista = []
for l in range(0, 5):
    n = int(input('Digite um numero: '))
    if l == 0 or n > lista[-1]:
        lista.append(n)
        print('Adicionado ao final da lista...')
    else:
        pos = 0
        while pos < len(lista):
            if n <= lista[pos]:
                lista.insert(pos, n)
                print(f'Adicionado na posicao {pos} da lista...')
                break
            pos += 1
print('-=-'*30)
print(f'Os valores digitados em ordem foram {lista}')
