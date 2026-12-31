#DESAFIO PARA MOSTRAR OS TIPOS PRIMITIVOS 

a = input('Digite algo: ')
print('O tipo primitivo desse valor é ', type(a))
print('Só tem espaços? ', a.isspace())
print('É um número? ', a.isnumeric())
print('É alfabético? ', a.isalpha())
print('É alfanumérico? ', a.isalnum())
print('Está em maiúscula? ', a.isupper())
print('Está em minúscula? ', a.islower())
print('Está capitalizada? ', a.istitle()) #Exemplo: Da TRUE quando escrever assim "Python" com apenas uma letra em maiúscula