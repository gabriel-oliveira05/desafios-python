# CONVERSOR DE MEDIDAS

medida = float(input('Uma distância em metros: '))
km = medida / 1000
hm = medida / 100
dam = medida / 10
dm = medida * 10
cm = medida * 100
mm = medida * 1000

print('A medida de {}m corresponde a {}km. ' 
'\nA medida de {}m corresponde a {}hm. ' 
'\nA medida de {}m corresponde a {}dam. ' 
'\nA medida de {}m corresponde a {}dm. ' 
'\nA medida de {}m corresponde a {}cm. ' 
'\nA medida de {}m corresponde a {}mm.'.format(medida, km, medida, hm, medida, dam, medida, dm, medida, cm, medida, mm))