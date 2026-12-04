#Crie um programa que pergunte a quantidade de Km percorridos por um carro alugado e a quantidade de dias pelo qual ele foi alugado. Calcule o preco a pagar, sabendo que o carro custa $60 e $0.15 por Km rodado

days = int(input("How many days did you use the car: "))
km = float(input("How many km did you drive: "))
paid = days * 60 + (km * 0.15)
print("The total amount you have to pay for renting the car is {:2}".format(paid))
