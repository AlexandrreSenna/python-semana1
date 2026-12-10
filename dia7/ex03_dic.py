agenda= {'ana':'1', 'alexandre': '2', 'carlos': '3'}

nome= str(input('Digite o nome do contato: '))

if nome in agenda:
    print(agenda[nome])
else:
    print('contato não encontrado')