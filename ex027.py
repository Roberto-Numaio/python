# Crie um programa que leia o nome completo de uma pessoa e apresente separadamente o primeiro e o último nome.

n = input('Digite seu nome completo: ').strip()
nome = n.split()
print('Muito prazer em te conhecer {}'.format(n))
print('Seu primeiro nome e: {}'.format(nome[0]))
print('Seu ultimo nome e: {}'.format(nome[len(nome)-1]))
