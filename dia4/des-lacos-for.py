#Desafio 01 - aparecer todos os número pares de 0 a 50
for c in range(1, 51):
    if c % 2 == 0:
        print(c)
print('Fim')

#Desafio 02 - Contagem Regressiva
import time
for cont in range(10, -1, -1):
    print(cont)
    sleep(1)
print('Acabou')

#Desafio 03 - Soma ímpares múltiplos de três
s= 0
for i in range (1, 501, 2):
    if i % 3 == 0:
        s += i
        print (i)
print('A soma de todos os número somados múltiplos de 3 resulta em {} '.format(s))

#Desafio 04 - tabuada v2
num= int(input('Digite um número para conferir a sua tabuada.'))
for c in range (1, 11):
    print('{} x {} = {}'.format(num, c, num*c))
print('Fim.')

#Desafio 05 - soma de números pares
s = 0
c = 0
for i in range (1,7):
    num= int(input('Digite um número: '))
    if num % 2 == 0:
        s += num
        c += 1
print('Você informou {} números pares e a soma foi {}'.format(c, s))

