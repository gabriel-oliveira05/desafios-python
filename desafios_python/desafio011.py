# PINTANDO PAREDE

larg = float(input('Largura da parede: '))
alt = float(input('Altura da parede: '))
a = larg * alt
tinta = a / 2

print('Sua parede tem a dimensão de {:.2f}X{:.2f} e sua área é de {:.1f}m². \n\nPara pintar essa parede, você precisará de {:.1f}l de tinta.'.format(larg, alt, a, tinta))