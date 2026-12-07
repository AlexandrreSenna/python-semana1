import random
n = random.randint(1, 20)
while True:
    n1 = int(input('tente adivinhar o número sorteado '))
    if n1 > n:
        print('menos')
    elif n1 < n:
        print('mais')
    else:
        print('Ganhou!!!')
        break
    
