frutas = ['goiaba', 'morango', 'pera']
print(frutas)

print(len(frutas))

frutas.append('uva')
print(frutas[3])

frutas.insert(0, 'kiwi')
print(frutas)

frutas.remove('morango')
print('morango' in frutas)

for n in frutas:
    print(n)

numeros = [10, 20, 30]
numeros.append(40)
print(numeros[1])
print(len(numeros))
