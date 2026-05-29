# Criando o dicionário com os dados do aluno
aluno = {
    "nome": "Mariana Silva",
    "idade": 17,
    "notas": [8.5, 9.0, 7.5]
}

# Calculando a média das notas para enriquecer a exibição
media = sum(aluno["notas"]) / len(aluno["notas"])

# Exibindo os dados armazenados no console
print("--- Dados do Aluno ---")
print(f"Nome: {aluno['nome']}")
print(f"Idade: {aluno['idade']} anos")
print(f"Notas: {aluno['notas']}")
print(f"Média Final: {media:.2f}")