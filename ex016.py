#Crie um programa que leia um numero Real qualquer pelo trecloado e mostre na tela a sua porcao inteira.
'''
Ex: Digite um numero: 3.14
O numero 3.14 tem parte inteira 3
'''

from math import trunc
num = float(input("Digite um numero: "))
inteiro = trunc(num)
print('O numero {} tem a parte inteira {}'.format(num, inteiro))
