n1= int(input('digite um número:'))

n2= int(input('digite outro número:'))
s= n1+n2

#aprendendo a usar o format
print('A soma entre {} e {} é igual a {}'.format(n1, n2, s)) 


#começando tipos primitivos

m= input('Digite algo: ')
print('O tipo primitivo desse valor é', type(m))
print('é um número?', m.isnumeric())
print('é alfabético?', m.isalpha())
print('é alfanumérico?', m.isalnum())
print('está em maiúsculas?', m.isupper())
print('está em minúsculas?', m.islower())
print('é apenas espaço?', m.isspace())
print(m.isprintable())

#operadores aritméticos

z1= int(input('digite um número:'))

z2= int(input('digite outro número:'))
x= z1*z2

print('A multiplicação entre {} e {} é igual a {}'.format(z1, z2, x)) 




