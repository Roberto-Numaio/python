#Crie um prgrama que leia a largura de uma parede em metros, calcule a sua area e a quantidade de tinta necessaria para pinta-la, sabendo que cada litro de tinta pinta uma area de 2m^2

height = int(input("Write the heigth of the wall: "))
width = int(input("Write the width of the wall: "))

print("in this {}x{} wall, the area of the wall is equal to {} and you will use {}l of paint in the wall".format(height, width, (height*width), (height*width)/2))
