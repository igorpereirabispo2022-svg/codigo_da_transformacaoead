# Definindo a função que recebe uma lista de notas
def calcular_media(notas):
    # Calcula a média somando todas as notas e dividindo pela quantidade
    media = sum(notas) / len(notas)
    
    print(f"\nMédia do aluno: {media:.2f}")
    
    # Verifica o status de aprovação
    if media >= 7.0:
        print("Situação: APROVADO! 🎉")
    else:
        print("Situação: REPROVADO. 📚")

# Testando a função com um exemplo de notas
notas_do_aluno = [8.5, 6.0, 7.5] # Média dará 7.33
calcular_media(notas_do_aluno)