# CALCULANDO DESCONTOS

preco = float(input('Qual o preço do produto? R$'))
novo = preco - (preco * 5 / 100) #esse 5 / 100 é porcentagem 
print('O produto que custava R${:.2f} reais, promoção com desconto de 5% vai custar R${:.2f} reais!'.format(preco, novo))
