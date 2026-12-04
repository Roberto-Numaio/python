#Crie um programa que Leia o sexo de uma pessoa e continue a solicitar a informação até que seja introduzido um valor válido.

genero = input("Qual e seu genero [M/F]: ")

while genero not in "MmFf":
    genero = input("Genero invalido. Por favor, digite novamente [M/F]: ")
print("Genero {} registrado com sucesso!".format(genero))