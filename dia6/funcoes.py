def dizer_oi():
    print('Oi!')

def saudacao(nome): #funçao com parametro, nome é um espaço vazio que vai receber o valor que você entregar na hora que chamar a def
    print('Olá, {}!'.format(nome))

def dobro(num): #função com saída, o return devolve o valor ja estipulado que pode ser guardado numa variavel
    return num * 2

def soma(a, b):
    return a + b

def s1(c, d):
    print('C = {} e D = {}'.format(c, d))
    s = c * d
    print('A multiplicação C X D = {}'.format(s))

def cont(*num1):
    print(num1)

#PROGRAMA PRINCIPAL 

dizer_oi()
dizer_oi()

saudacao('Alexandre, meu chefe. ')

res = dobro(5)
print(res)

x = soma(2, 3)
print(x)
print(soma(10, 5)) #ex dele sendo escrito de duas formas, uma definindo um valor em uma variavel previamente e a outra ja dentro do print.

s1 (7, 7)

cont(6, 7, 67)
cont(6, 9, 69)
cont(666666666666666666666)
