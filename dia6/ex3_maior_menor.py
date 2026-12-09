numeros = [4, 9, 1, 7]
numeros.sort(reverse=True)
soma = 0

for c, v in enumerate(numeros):
    print('Na posição {} encontrei o valor {}!'.format(c, v))
print('Fim!')

for n in numeros:
    soma += n

print('O maior número é {} o menor é {} e a soma de todos eles resulta em: {}'.format(numeros[0], numeros[3], soma))