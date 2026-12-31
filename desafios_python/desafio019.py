# SORTEANDO UM ITEM NA LISTA

import random
nome1 = str(input('Primeiro aluno: '))
nome2 = str(input('Segundo aluno: '))
nome3 = str(input('Terceiro aluno: '))
nome4 = str(input('Quarto aluno: '))
lista = [nome1, nome2, nome3, nome4]
sorteio = random.choice(lista)  # CHOICE É O QUE USAMOS PARA DORTEAR NOMES 
print('O aluno escolhido foi {}'.format(sorteio))