for c in range(1, 11):
    print('Olá Beta')
print('FIM')

i= int(input('Início: '))
f= int(input('Fim: '))
p= int(input('Passo: '))

for c in range(i, f+1, p):
    print(c)
print('FIM')



s= 0
n1= int(input('Quantos números você quer somar? '))
for c in range(0, n1):
    n= int(input('Digite um valor: '))
    s += n 
print('a soma resulta em {}'.format(s))











