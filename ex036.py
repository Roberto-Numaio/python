#Crie um programa que Leia o valor de uma casa, o salário do comprador e a quantidade de anos para pagar. Calcule a prestação mensal e verifique se o empréstimo pode ser aprovado, considerando o limite de comprometimento salarial.

casa = float(input('Qual e o valor da casa? '))
salario = int(input('Qual e o seu salario? '))
anos = float(input('Em quantos anos voce vai pagar? '))
parcela = casa / (anos * 12)
minimo = salario * 30 / 100
print('Para pagar uma casa de {:.2f}$ a prestacao sera de {:.2f}$'.format(casa, parcela))
if parcela <= minimo:
    print('Emprestimo pode ser concedido')
else:
    print('Emprestimo NEGADO')
