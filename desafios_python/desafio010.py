# CONVERSOR DE MOEDAS

real = float(input('Quanto de dinheiro você tem na carteira? R$'))
dolar = real / 5.68
euro = real / 6.06
print('Com R${:.2f} reais, você pode comprar US${:.2f} dolares!'.format(real, dolar))
print('Com R${:.2f} reais, você pode comprar EUR${:.2f} euros!'.format(real, euro))