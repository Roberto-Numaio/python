#Crie um programa que Leia a distância de uma viagem e calcule o preço da passagem, considerando tarifas diferentes para viagens até 200 km e superiores a 200 km.

dista = float(input('Qual e a distancia da viagem: '))
if dista <= 200:
    print('O preco de passagem da viagem custa {:.2f} reais.'.format(dista*0.50))
else:
    print('O preco da passage da viagem custa {:.2f}reais.'.format(dista*0.45))
