n= int(input('Digite um número: '))
if n % 2 == 0:
    print('O número {} é par'.format(n))
else:
    print('O número {} é impar'.format(n))

idade= int(input('Digite sua idade: '))
if idade <= 17:
    print('Você não pode tirar CNH')
elif idade >= 18 and idade <= 67:
    print('Você pode tirar CNH')
else:
    print('Por favor ande na faixa da direita')

nota= float(input('Digite sua nota: '))
if nota >= 7:
    print('Parabéns! Você foi aprovado!')
elif nota >= 5 and nota < 7:
    print('Você está de recuperação!')
else:
    print('Você foi reprovado!')

num1= int(input('Digite o primeiro número: '))
num2= int(input('Digite o segundo número: '))
num3= int(input('Digite o terceiro número: '))

if num1 > num2 and num1 > num3:
    print('O maior número é {}'.format(num1))
elif num2 > num1 and num2 > num3:
    print('O maior número é {}'.format(num2))
else:
    print('O maior número é {}'.format(num3))

ano= int(input(' Diga um ano: '))
if ano % 4 ==00 and ano % 100 != 0 or ano % 400 == 0:
    print('O ano {} é bissexto!'.format(ano))
else:
    print('O ano {} não é bissexto!'.format(ano))


import random
coin= int(input('Digite 0 para cara e 1 para coroa: '))
m= random.randint(0, 1)
if coin == m:
    print('Parabéns! Você acertou!')
elif coin != 0 and coin != 1:
    print('Você escreveu um número inválido! Tente novamente!')
else:
    print('Você errou! O número que o computador pensou foi {}'.format(m))
