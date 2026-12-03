#operadores logicos/aritmeticos
n1= float(input('Digite um número: '))
n2= float(input('Digite outro número: '))
print('a soma resulta em: {}\n a subtração resulta em: {}\n a multiplicação resulta em: {}\n a divisão resulta em: {}'.format(n1+n2, n1-n2, n1*n2, n1/n2))

#converter temperatura de °C para °F
temp= float(input('Digite a temperatura em °C: '))
print('A temperatura de {}°C corresponde a {}°F'.format(temp, temp*1.8+32))

#cálculo de gorjeta
conta= float(input('Qual é o valor da conta? '))
gorjeta= conta*0.10
print(' o valor da gorjeta é de R${} e o valor total a ser pago é de R${}'.format(gorjeta, conta+gorjeta))

#ano de nasc
nasc= int(input('Digite o ano de seu nascimento: '))
idade= 2026-nasc
print('Você tem {} anos em 2026.'.format(idade))

