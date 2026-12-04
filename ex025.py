#Crie um programa que leia o nome de uma pessoa e diga se ela tem "SILVA" no nome

nome = input("Digite seu nome: ").strip()
print('O seu nome tem SILVA? {}'.format('SILVA' in nome.upper()))
