#crie um programa que Leia uma frase e verifique se ela pode ser lida da mesma forma de trás para a frente, desconsiderando espaços.

print('-=-'*10)
print('Palindromos')
print('-=-'*10)

frase = str(input('Digite uma frase: ')).strip().upper()
palavras = frase.split()    
junto = ''.join(palavras)
inverso = ''
for letra in range(len(junto) - 1, -1, -1):
    inverso += junto[letra]
print('O inverso de {} é {}'.format(junto, inverso))
if inverso == junto:
    print('Temos um palindromo!')
else:
    print('A frase digitada nao e um palindromo!')