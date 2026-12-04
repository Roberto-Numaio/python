'''
Crie um programa que leia uma frase pelo teclado e mostre:
- Quantas vezes a letra "A" aparece;
- Em que posicao ela aparece pela primeira vez;
- Em que posicao ela aparece pela ultima vez
'''

frase = input('Digite uma frase: ').upper().strip()
print('A letra A aparece {} na frase {}'.format(frase.count('A'), frase))
print("A primeira letra A apareceu na posicao {}".format(frase.find('A')+1))
print('A ultima letra A apareceu na posicao {}'.format(frase.rfind("A")+1))
