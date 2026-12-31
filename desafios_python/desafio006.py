# DESAFIO DOBRO, TRIPLO E RAIZ QUADRADA

n = int(input('Digite um número: '))
#d = n * 2
#t = n * 3
#r = n ** (1/2) # -> ISSO É UMA RAIZ QUADRADA

#print('O dobro de {} vale {}. \nO triplo de {} vale {}. \nA raiz quadrada de {} é igual a {:.2f}.'.format(n, (n*2), n, (n*3), n, (n**(1/2))))

print('O dobro de {} vale {}. \nO triplo de {} vale {}. \nA raiz quadrada de {} é igual a {:.2f}.'.format(n, (n*2), n, (n*3), n, pow(n, (1/2)))) #isso tambem é raiz quadrada

