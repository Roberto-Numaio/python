#Crie um programa que Leia vários números inteiros até que o utilizador decida parar. Apresente a quantidade de números introduzidos e a soma entre eles.

num = cont = soma = 0
num = int(input('Digite um numero [999 para parar]: '))
while num != 999:
    soma += num
    cont += 1
    num = int(input('Digite um numero [999 para parar]: '))
print('Voce digitou {} numeros e a soma entre eles foi {}'.format(cont, soma))
