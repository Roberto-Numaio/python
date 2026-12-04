#Crie um programa que leia as duas notas de um aluno. Calcule emostre a sua media

n1 = float(input("Write your 1st score: "))
n2 = float(input("Write your 2nd score: "))

print("Your 1st score was {} and your 2nd {}. \n Your average is {:.3f}".format(n1, n2, (n1+n2)/2))
