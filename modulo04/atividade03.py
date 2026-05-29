# Conjunto inicial de números
numeros = [12, 45, 7, 22, 34, 89, 50, 3, 18, 91]

# Listas auxiliares para separação
pares = []
impares = []

# Percorrendo o conjunto de números
for num in numeros:
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

# Exibindo as categorias separadamente
print(f"Lista original: {numeros}")
print(f"Números Pares: {pares}")
print(f"Números Ímpares: {impares}")