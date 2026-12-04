#Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos euros pode comprar. Considera 1$ = 0.89€

n = int(input("How much do you have in your wallet: "))

print ('With {:2}$ you can buy {:2}€'.format(n, n*0.89))
