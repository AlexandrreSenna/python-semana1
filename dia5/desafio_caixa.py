total= 0
while True:
    n= float(input('Informe o preço dos Itens: \n Use 0 para sair '))
    total += n 
    print('O valor dos itens informados resulta em {}'.format(total))
    if n == 0:
        print('Saiu. ')
        break
    
'''tive dificuldade em como eu ia fazer pra somar os valores de n, 
porem por ja ter feitos alguns exers tive ideia de colocar uma variavel total e 
completar com o += para chegar no resultado'''
