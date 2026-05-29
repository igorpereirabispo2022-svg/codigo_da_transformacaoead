print("--- Calculadora Segura (Divisão) ---")

try:
    # Capturando as entradas do usuário
    numerador = float(input("Digite o numerador (dividendo): "))
    denominador = float(input("Digite o denominador (divisor): "))
    
    # Tentando realizar a divisão
    resultado = numerador / denominador
    print(f"Resultado: {resultado}")

except ZeroDivisionError:
    # Tratando especificamente o erro de divisão por zero
    print("❌ Erro: Não é possível dividir um número por zero!")

except ValueError:
    # Tratando o erro caso o usuário digite texto em vez de números
    print("❌ Erro: Por favor, digite apenas números válidos.")