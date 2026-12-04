'''
Crie um programa que leia o nome completo de uma pessoa e mostre:
- O nome com todas as letras Maiusculas e Minusculas;
- Quantas letras tem ao todo (sem contar com os espacos); 
- Quantas letras tem o primeiro nome
'''

nome = input('Digite seu nome completo: ')
dividido = nome.split()
print('Seu nome em maiusculas e: {}!'.format(nome.upper()))
print('Seu nome em minusculas e: {}!'.format(nome.lower()))
print('Seu nome tem {} letras!'.format(len(nome.strip().replace(' ', ''))))
print('Seu primeiro nome tem {} letras!'.format(len(dividido [0])))
