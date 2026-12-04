#Um professor quer sortear um dos 4 alunos para apagar o quadro. Crie um programa que ajude ele, lendo o nome deles e escrevendo o nome do escolhido

from random import choice
a1 = input('Nome do primeiro aluno: ')
a2 = input('Nome do segundo aluno: ')
a3 = input('Nome do terceiro aluno: ')
a4 = input('Nome do quarto aluno: ')
lista = [a1, a2, a3, a4]
escolhido = choice(lista)
print('O aluno selecionado para limpar o quadro e: {}'.format(escolhido))
