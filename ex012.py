#Crie um progragrama que leia o preco de um produto e mostre na tela o seu novo preco com 5% de desconto

priceProduct = int(input("What is the price of the product: "))
discount = '5%'

print ("This product costs {}$, with {} discount the new price is {}".format(priceProduct, discount, (priceProduct - ( (priceProduct*5) /100) )))
      