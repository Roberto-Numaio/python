#Crie um programa que leia um valor em metros e escreva convertido em centimetros e milimetros

n = float(input("Write a number in m: "))
print("Your number is {}m. \n {:.0f}cm \n {:.0f}mm".format(n, n*100, n*1000))
