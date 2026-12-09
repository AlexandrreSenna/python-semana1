total= 0
while True:
    n= float(input('Digite um número para realizar a soma ou 0 para sair. '))
    if n != 0:
        total += n
        print('O valor da soma resulta em {}'.format(total))
    else:
        print('Saiu')
        break
