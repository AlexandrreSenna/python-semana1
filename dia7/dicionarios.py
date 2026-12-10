dados= {'nome':'Alexandre', 'idade':19} 
#'nome' = chave 'Alexandre' = valor 
#'nome':'Alexandre', 'idade':19 = Items

filme= {'titulo': 'A Odisseia', 'ano':2026, 'diretor': 'Christopher Nolan'}
locadora= [filme]

#Lista usa [ ] e posição (frutas[0]). Dicionário usa { } e nome da chave (dados['nome']).
#A diferença do dicionário é que cada campo guarda um par e que diferente das listas a chave dele pode ser declarada, como no exemplo 'nome':'Alexandre' 


print(dados['nome'])
print(dados['idade'])

dados['sexo'] = 'M'

del dados['idade']

dados['idade'] = '19'


print(filme.values())
print(filme.keys())
print(filme.items())

for k, v in filme.items():
    print('O {} é {}'.format(k, v))

print(locadora[0]['ano'])
