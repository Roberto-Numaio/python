#Crie um programa que leia a velocidade de um veículo. Se ultrapassar 80 km/h, informe que foi multado e calcule o valor da multa.

velocidade = int(input("Qual e a velocidade do carro em analise: "))
multa = 7 * (velocidade - 80)
if velocidade > 80:
    print('Excesso de velocidade!!!! \n Multado')
    print('A multa sera de {} reais'.format(multa))
else: 
    print('Obrigado por respeitar as normas da estrada')
print('Boa viagem.')
