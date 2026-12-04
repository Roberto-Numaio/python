#Crie um programa que leia o nome de uma cidade e diga se ela comeca ou nao com "MAPUTO"

cidade = input("Qual e o nome da tua cidade: ").strip()
print(cidade[:6].upper() == 'MAPUTO')
