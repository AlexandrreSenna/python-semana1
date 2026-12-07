num= int(input('Informe o número que você deseja ver a tabuada. '))
cont= 1
while cont <= 10:
    print('A tabuada do número informado é {} X {} = {}'.format(num, cont, num*cont))
    cont += 1
#por nao ter um teto max que nem o laço for é necessario colocar esse contador para impor um limite e conseguir algo para multiplicar o número informado.

