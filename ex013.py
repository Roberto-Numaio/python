#Crie um programa que leia o salario de um funcionario e mostre o seu novo salario com 15% de aumento

salary = int(input("what is your salary: "))
salaryIncrease = '15%'
print("Congratulations, you received an increase of {} in your salary, your old salary was {} and your new salary is {}!!!!".format(salaryIncrease, salary, salary + ((salary * 15)/100)))
