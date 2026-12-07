contador = 1                 # 1. ponto de partida
while contador <= 3:         # 2. condição: enquanto for verdadeira, repete
    print("Oi!")
    contador += 1            # 3. atualização

while True:
    numero = int(input("Digite 0 para sair: "))
    if numero == 0:
        break
    print("Você digitou {}".format(numero))
    
