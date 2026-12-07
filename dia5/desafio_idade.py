while True:
    idade = int(input('Informe a sua idade: '))
    if idade < 0 or idade > 120:
        print('Digite sua idade de novo. ')
    else:
        print('Fim')
        break
