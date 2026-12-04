#Desafio 28 Curso em vídeo 
import random
n1= random.randint(0, 5)
n2= int(input('Tente advinhar o número que o computador pensou entre 0 e 5: '))

if n1 == n2:
    print('Parabéns! Você acertou!')
else:
    print('Você errou! O número que o computador pensou foi {}'.format(n1))
print('Obrigado por jogar!')

#Desafio 29 Curso em vídeo
vel= int(input('Qual velocidade seu carro passou no radar? '))
if vel > 80:
    print('Você foi multado! O valor da multa é de R${}'.format((vel-80)*7))
else:
    print('Você não foi multado.')

#Desafio 30 Curso em vídeo
n= int(input('Digite um número: '))
if n % 2 == 0:
    print('O número {} é par!'.format(n))
else:
    print('O número {} é ímpar!'.format(n))

#Desafio 31 Curso em vídeo
d = int(input('Digite a distância da viagem em km: '))
if d <= 200:
    print(' O valor da passagem é R${}'.format(d*0.50))
else:
    print(' O valor da passagem é R${}'.format(d*0.45))

#Desafio 32 Curso em vídeo
ano = int(input('Digite um ano:'))
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print('O ano {} é bissexto!'.format(ano))
else:
    print('O ano {} não é bissexto!'.format(ano))

#Existe a opção do modulo calendar

import calendar
ano1 = int(input('Digite um ano:'))
if calendar.isleap(ano1):
    print('O ano {} é bissexto!'.format(ano1))
else:
    print('O ano {} não é bissexto!'.format(ano1))
    
