# Definindo a função que retorna múltiplos valores
def maior_menor(lista_numeros):
    maior = max(lista_numeros)
    menor = min(lista_numeros)
    return maior, menor  # Retorna os dois valores como uma tupla

# Lista de teste
valores = [34, 12, 89, 5, 23, 71]

# Chamando a função e salvando as respostas em variáveis separadas
maior_valor, menor_valor = maior_menor(valores)

print(f"Lista analisada: {valores}")
print(f"O maior valor é: {maior_valor}")
print(f"O menor valor é: {menor_valor}")