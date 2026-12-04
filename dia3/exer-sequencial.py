n1= float(input("Digite sua primeira nota: "))
n2= float(input("Digite sua segunda nota: "))
n3= float(input("Digite sua terceira nota: "))
n4= float(input("Digite sua quarta nota: "))

media= (n1+n2+n3+n4)/4
print('A média do aluno é {}'.format(media))

#calculando a area de um circulo =)
import math

raio= float(input('Digite o valor do raio.'))
area = (math.pi * (raio**2))
print('A área do círculo é {}'.format(area))

#cálculo de salário por horas
val_hora= float(input('Digite o valor da hora trabalhada: '))
horas= float(input('Digite a quantidade de horas trabalhadas: '))

salario= val_hora * horas
print('O salário do funcionário é {}'.format(salario))