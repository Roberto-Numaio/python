#Crie um programa que Leia uma expressão matemática que contenha parênteses e determine se a expressão está corretamente aberta e fechada.

expr = str(input('Digite uma expressao: '))
pilha = []
for simb in expr:
    if simb == '(':
        pilha.append(simb)
    elif simb == ')':
        if len(pilha) > 0:
            pilha.pop()
        else:
            pilha.append(simb)
            break
if len(pilha) == 0:
    print('Sua expressao esta valida!')
else:
    print('Sua expressao esta invalida!')
