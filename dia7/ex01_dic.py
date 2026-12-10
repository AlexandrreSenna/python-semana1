#Exercicio 90
aluno= dict()
aluno['nome'] = str(input('Digite o nome do aluno. '))
aluno['media'] = float(input('Digite a média do aluno '))
if aluno ['media'] >= 7:
    aluno ['situação'] = 'Aprovado'
elif 5<= aluno ['media'] < 7:
    aluno ['situação'] = 'Recuperação'
else:
    aluno ['situação'] = 'Reprovado'

for k, v in aluno.items():
    print('{} é igual a {}'.format(k, v))

